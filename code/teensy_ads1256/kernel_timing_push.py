#!/usr/bin/env python3
"""kernel_timing_push.py — fractional push detection via COMPUTE TIMING.

NOT DFT / NOT WiFi signal structure. This is the conduit paradigm:
run a hash kernel at each two-tone gate fire and measure how long it
takes (dt_ns). The coil modulates the computational environment, not
a voltage signal.

Ported from cr_raw_capture.py (2026-09-23) for local Dragonseye + COM10.
The original showed clear 0.12-0.47ms timing deltas in simul_pi5_openclaw.

PROTOCOL:
  1. Start TRUE canonical two-tone drive via COM10
  2. Set all coils to working offset
  3. Long baseline kernel-timing capture (no push)
  4. For each delta (few steps, long captures):
     For each leg (0, 1, 2):
       a. Push: O {leg} {work_offset + delta}
       b. Settle
       c. LONG kernel-timing capture (pushed state)
       d. Reset: O {leg} {work_offset}
       e. Settle
       f. LONG kernel-timing capture (reference state)
  5. Stop drive
  6. Inline analysis: mean dt_ns push vs ref

Usage:
  python kernel_timing_push.py --port COM10 --no-prompt
  python kernel_timing_push.py --port COM10 --cap 60 --work-offset -15
"""
import argparse, json, time, sys, os, math, struct, hashlib

try:
    import serial
except ImportError:
    sys.exit("pip install pyserial")
try:
    import numpy as np
except ImportError:
    sys.exit("pip install numpy")

# ── kernel (identical to cr_raw_capture.py) ──────────────────────────
MASK = 0xFFFFFFFF
KERNEL_ROUNDS = 16
KERNEL_DATA_N = 256

def myhash(v):
    v = ((v >> 16) ^ v) * 0x45d9f3b & MASK
    v = ((v >> 16) ^ v) * 0x45d9f3b & MASK
    return (v >> 16) ^ v

def run_kernel(data, rounds=KERNEL_ROUNDS):
    vals = [int(v) & MASK for v in data]
    idx = [0] * len(vals)
    for _ in range(rounds):
        for i in range(len(vals)):
            vals[i] = myhash(vals[i])
            idx[i] = 2 * idx[i] + (1 if vals[i] % 2 == 0 else 2)
    d = 0
    for v in vals:
        d = (d * 1000003 + v) & MASK
    return d

DATA = [(i * 2654435761) & MASK for i in range(KERNEL_DATA_N)]

# ── two-tone gate (identical to cr_raw_capture.py) ───────────────────
BASE_FREQ = 16.0
OVERLAY_FREQ = 20.0
OVERLAY_DUTY = 1.0
COIL_PHASE_OFFSETS = [0.0, 2 * math.pi / 3, 4 * math.pi / 3]

def two_tone_gate(t_sec, coil_index):
    phase1 = (t_sec * 2 * math.pi * BASE_FREQ) % (2 * math.pi)
    phase2 = (t_sec * 2 * math.pi * OVERLAY_FREQ + COIL_PHASE_OFFSETS[coil_index]) % (2 * math.pi)
    return (phase1 < math.pi) ^ (phase2 < (math.pi * OVERLAY_DUTY))

# ── serial helpers (from fractional_percoil_push.py) ─────────────────
PORT = "COM10"
DRIVE_SEQ = [
    ("x",       0.5),
    ("O 0 0",   0.2),
    ("O 1 0",   0.2),
    ("O 2 0",   0.2),
    ("TD 100",  0.2),
    ("T 20",    0.2),
    ("TM 1",    0.2),
    ("M 3",     0.2),
    ("K 0",     0.2),
    ("L 16",    0.8),
]
STOP_SEQ = [("x", 0.5)]

def cmd(s, c, wait=0.3):
    s.write((c + "\n").encode())
    time.sleep(wait)
    resp = s.read(s.in_waiting or 1).decode(errors="replace").strip()
    print(f"  > {c}  =>  {resp[:120]}")
    return resp

# ── mesh t-state beat (caesura 2026-11-25, Brian direct: "wire publish_t3 into the COM10 loop") ──
# HONEST COMMANDED-PHASE LEDGER — the sanctioned salvage framing of
# drift-tunnel-op-compute-primitive: this rig COMMANDS offsets and measures
# kernel timing; it has NO realized-phase read. So phase_deg here is the
# ASSIGNED (commanded) offset, never a read; mag is 0.0 (no magnitude
# observable on this path); the source string says all of this out loud.
# No target_deg: phi is free (withdrawn-coil-target-90-pi-r-5).
# Beats fire at STATE TRANSITIONS ONLY — never inside capture_kernel_timing,
# where a redis write would perturb the ns-level dt_ns measurement.
try:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "..", "cr_mesh", "teensy_three_rocks"))
    from tstate_publish import publish as _tstate_publish
except Exception:
    _tstate_publish = None    # mesh beat unavailable; the bench run is never blocked

def publish_beat(leg_offsets, lead=None):
    """Publish the rig's commanded state to cadence:tworocks:t-state. Never raises."""
    if _tstate_publish is None:
        return
    try:
        pd = leg_offsets[lead if lead is not None else 0]
        _tstate_publish(BASE_FREQ, pd, 0.0, lead=lead, phases=list(leg_offsets),
                        source="kernel-timing COM10 — commanded-phase ledger "
                               "(assigned offsets, no realized-phase read on this rig)")
    except Exception:
        pass

# ── kernel timing capture ────────────────────────────────────────────
def capture_kernel_timing(seconds, label=""):
    """Run the two-tone gate + hash kernel for `seconds`, return list of
    (wall_us, dt_ns, coil_idx, fired) tuples for every fire."""
    period = 1.0 / BASE_FREQ
    t_start = time.time()
    perf_origin = time.perf_counter_ns()
    wall_origin = time.time_ns()
    records = []
    cycle = 0
    n_fires = 0

    while time.time() - t_start < seconds:
        t_cycle = time.time()
        elapsed = t_cycle - t_start

        for coil_idx in range(3):
            gate = two_tone_gate(elapsed, coil_idx)
            if gate:
                t0 = time.perf_counter_ns()
                run_kernel(DATA)
                t1 = time.perf_counter_ns()
                dt_ns = t1 - t0
                n_fires += 1
            else:
                dt_ns = 0

            wall_us = (time.time_ns() - wall_origin) // 1000
            records.append((wall_us, dt_ns, coil_idx, 1 if gate else 0))

        cycle += 1
        dt = time.time() - t_cycle
        sleep = period - dt
        if sleep > 0:
            time.sleep(sleep)

    elapsed_actual = time.time() - t_start
    if label:
        print(f"    {label}: {cycle} cycles, {n_fires} fires, {elapsed_actual:.1f}s")
    return records

def analyze_timing(records):
    """Extract mean/std/median dt_ns for fired records only."""
    fired = [r for r in records if r[3] == 1]
    if not fired:
        return None
    dts = np.array([r[1] for r in fired], dtype=np.float64)
    per_coil = {}
    for ci in range(3):
        coil_dts = np.array([r[1] for r in fired if r[2] == ci], dtype=np.float64)
        if len(coil_dts) > 0:
            per_coil[f"c{ci}_mean_ns"] = float(np.mean(coil_dts))
            per_coil[f"c{ci}_std_ns"] = float(np.std(coil_dts))
            per_coil[f"c{ci}_median_ns"] = float(np.median(coil_dts))
            per_coil[f"c{ci}_n"] = len(coil_dts)
    return {
        "all_mean_ns": float(np.mean(dts)),
        "all_std_ns": float(np.std(dts)),
        "all_median_ns": float(np.median(dts)),
        "all_n": len(dts),
        **per_coil,
    }

# ── main ─────────────────────────────────────────────────────────────
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default=PORT)
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--cap", type=float, default=30.0,
                    help="Capture seconds per state (default 30)")
    ap.add_argument("--baseline-cap", type=float, default=60.0,
                    help="Baseline capture seconds (default 60)")
    ap.add_argument("--settle", type=float, default=2.0)
    ap.add_argument("--work-offset", type=float, default=-15.0)
    ap.add_argument("--deltas", type=float, nargs="+", default=None,
                    help="Push deltas in degrees (default: 5 steps)")
    ap.add_argument("--legs", type=int, nargs="+", default=[0, 1, 2])
    ap.add_argument("--no-prompt", action="store_true")
    ap.add_argument("--core", type=int, default=0,
                    help="CPU core to pin (default 0)")
    args = ap.parse_args()

    # pin CPU for timing stability
    try:
        if sys.platform == "win32":
            import ctypes
            ctypes.windll.kernel32.SetProcessAffinityMask(
                ctypes.windll.kernel32.GetCurrentProcess(), 1 << args.core)
            print(f"  Pinned to core {args.core}")
        else:
            os.sched_setaffinity(0, {args.core})
            print(f"  Pinned to core {args.core}")
    except Exception as e:
        print(f"  Could not pin CPU: {e}")

    if args.deltas is None:
        args.deltas = [22.5, 5.625, 1.0, 0.1, 0.01, 0.001]

    work_offset = args.work_offset

    # data directory
    run_id = time.strftime("%Y%m%d_%H%M%S")
    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "data", f"kernel_timing_{run_id}")
    os.makedirs(data_dir, exist_ok=True)

    print(f"\n{'='*70}")
    print(f"  KERNEL TIMING FRACTIONAL PUSH")
    print(f"  cr_raw_capture paradigm — compute timing, not DFT")
    print(f"{'='*70}")
    print(f"  Port:          {args.port}")
    print(f"  Work offset:   {work_offset} deg")
    print(f"  Deltas:        {args.deltas}")
    print(f"  Legs:          {args.legs}")
    print(f"  Capture/state: {args.cap}s")
    print(f"  Baseline:      {args.baseline_cap}s")
    print(f"  Settle:        {args.settle}s")
    print(f"  Kernel:        {KERNEL_ROUNDS} rounds x {KERNEL_DATA_N} elements")
    print(f"  Gate:          {BASE_FREQ}/{OVERLAY_FREQ} Hz two-tone XOR")
    print(f"  Output:        {data_dir}")
    print(f"{'='*70}")

    if not args.no_prompt:
        input("\n  Press ENTER to start (or Ctrl-C to abort)...")

    # open serial
    s = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(1)
    s.reset_input_buffer()

    # start drive
    print("\n  Starting TRUE canonical drive...")
    for c, w in DRIVE_SEQ:
        cmd(s, c, w)
    time.sleep(2)

    # set working offset
    print(f"\n  Setting working offset {work_offset} deg on all coils...")
    for leg in range(3):
        cmd(s, f"O {leg} {work_offset}", 0.3)
    publish_beat([work_offset] * 3)
    print(f"  Settling {args.settle}s...")
    time.sleep(args.settle)

    # warmup kernel (get cache hot)
    print("\n  Warming up kernel (5s)...")
    _ = capture_kernel_timing(5.0, "warmup")

    # baseline
    print(f"\n  BASELINE capture ({args.baseline_cap}s)...")
    bl_records = capture_kernel_timing(args.baseline_cap, "baseline")
    bl_stats = analyze_timing(bl_records)

    # save baseline
    bl_path = os.path.join(data_dir, "baseline.json")
    with open(bl_path, "w") as f:
        json.dump({"label": "baseline", "work_offset": work_offset,
                   "seconds": args.baseline_cap,
                   "stats": bl_stats,
                   "n_records": len(bl_records)}, f, indent=2)

    print(f"\n  Baseline dt_ns: mean={bl_stats['all_mean_ns']:.0f}  "
          f"std={bl_stats['all_std_ns']:.0f}  "
          f"median={bl_stats['all_median_ns']:.0f}  "
          f"n={bl_stats['all_n']}")
    for ci in range(3):
        print(f"    c{ci}: mean={bl_stats[f'c{ci}_mean_ns']:.0f}  "
              f"std={bl_stats[f'c{ci}_std_ns']:.0f}  "
              f"n={bl_stats[f'c{ci}_n']}")

    # noise floor: split baseline into chunks
    n_chunks = 5
    chunk_size = len(bl_records) // n_chunks
    chunk_means = []
    per_coil_chunk_means = {ci: [] for ci in range(3)}
    for c in range(n_chunks):
        chunk = bl_records[c * chunk_size:(c + 1) * chunk_size]
        cs = analyze_timing(chunk)
        if cs:
            chunk_means.append(cs["all_mean_ns"])
            for ci in range(3):
                per_coil_chunk_means[ci].append(cs[f"c{ci}_mean_ns"])

    noise_std = np.std(chunk_means)
    per_coil_noise = {ci: np.std(per_coil_chunk_means[ci]) for ci in range(3)}
    print(f"\n  Noise floor (baseline {n_chunks}-chunk std of mean dt_ns):")
    print(f"    all: {noise_std:.2f} ns")
    for ci in range(3):
        print(f"    c{ci}: {per_coil_noise[ci]:.2f} ns")
    print(f"    2σ threshold: {2*noise_std:.2f} ns")

    # push-reset ladder
    results = []
    total_states = len(args.deltas) * len(args.legs) * 2  # push + ref
    state_num = 0

    print(f"\n{'='*70}")
    print(f"  PUSH-RESET LADDER  ({total_states} captures)")
    print(f"{'='*70}")

    for delta in args.deltas:
        for leg in args.legs:
            state_num += 1
            push_val = work_offset + delta

            # PUSH
            print(f"\n  [{state_num}/{total_states}] delta={delta} leg={leg}")
            print(f"    PUSH: O {leg} {push_val}")
            cmd(s, f"O {leg} {push_val}", 0.3)
            cur = [work_offset] * 3; cur[leg] = push_val
            publish_beat(cur, lead=leg)
            print(f"    Settling {args.settle}s...")
            time.sleep(args.settle)
            push_records = capture_kernel_timing(args.cap, f"push d={delta} L{leg}")
            push_stats = analyze_timing(push_records)

            state_num += 1

            # RESET
            print(f"    RESET: O {leg} {work_offset}")
            cmd(s, f"O {leg} {work_offset}", 0.3)
            publish_beat([work_offset] * 3, lead=leg)
            print(f"    Settling {args.settle}s...")
            time.sleep(args.settle)
            ref_records = capture_kernel_timing(args.cap, f"ref  d={delta} L{leg}")
            ref_stats = analyze_timing(ref_records)

            # compare
            if push_stats and ref_stats:
                d_all = push_stats["all_mean_ns"] - ref_stats["all_mean_ns"]
                det = "DETECT" if abs(d_all) > 2 * noise_std else "noise"
                print(f"    dt_ns delta (push-ref): {d_all:+.0f} ns  [{det}]")
                for ci in range(3):
                    d_ci = push_stats[f"c{ci}_mean_ns"] - ref_stats[f"c{ci}_mean_ns"]
                    det_ci = "DETECT" if abs(d_ci) > 2 * per_coil_noise[ci] else "noise"
                    print(f"      c{ci}: {d_ci:+.0f} ns  [{det_ci}]")

            entry = {
                "delta_deg": delta,
                "leg": leg,
                "push_stats": push_stats,
                "ref_stats": ref_stats,
            }
            results.append(entry)

    # stop drive
    print("\n  Stopping drive...")
    for c, w in STOP_SEQ:
        cmd(s, c, w)
    s.close()

    # save manifest
    manifest = {
        "run_id": run_id,
        "script": "kernel_timing_push.py",
        "paradigm": "compute_timing_not_DFT",
        "work_offset_deg": work_offset,
        "deltas": args.deltas,
        "legs": args.legs,
        "cap_seconds": args.cap,
        "baseline_seconds": args.baseline_cap,
        "kernel_rounds": KERNEL_ROUNDS,
        "kernel_data_n": KERNEL_DATA_N,
        "gate": f"{BASE_FREQ}/{OVERLAY_FREQ} Hz XOR",
        "baseline_stats": bl_stats,
        "noise_floor_ns": float(noise_std),
        "per_coil_noise_ns": {f"c{ci}": float(per_coil_noise[ci]) for ci in range(3)},
        "results": results,
    }
    manifest_path = os.path.join(data_dir, "manifest.json")
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)

    # summary table
    print(f"\n{'='*70}")
    print(f"  SUMMARY — kernel timing deltas (push - ref)")
    print(f"{'='*70}")
    print(f"  Noise floor: {noise_std:.2f} ns  (2σ = {2*noise_std:.2f} ns)")
    print(f"\n  {'delta':>10s} leg  {'d_all':>10s}  {'d_c0':>10s}  {'d_c1':>10s}  {'d_c2':>10s}  det")
    print(f"  {'-'*75}")

    detections = {ci: [] for ci in range(3)}
    for r in results:
        ps, rs = r["push_stats"], r["ref_stats"]
        if ps and rs:
            d_all = ps["all_mean_ns"] - rs["all_mean_ns"]
            d_coils = []
            any_det = False
            for ci in range(3):
                d_ci = ps[f"c{ci}_mean_ns"] - rs[f"c{ci}_mean_ns"]
                d_coils.append(d_ci)
                if abs(d_ci) > 2 * per_coil_noise[ci]:
                    detections[ci].append(r["delta_deg"])
                    any_det = True
            det_str = "DETECT" if any_det else "noise"
            print(f"  {r['delta_deg']:>10.4f} {r['leg']:>3d}  "
                  f"{d_all:>+10.0f}  {d_coils[0]:>+10.0f}  "
                  f"{d_coils[1]:>+10.0f}  {d_coils[2]:>+10.0f}  {det_str}")

    print(f"\n  DETECTION DEPTH:")
    for ci in range(3):
        if detections[ci]:
            print(f"    c{ci}: {len(detections[ci])} detections, "
                  f"smallest = {min(detections[ci])} deg")
        else:
            print(f"    c{ci}: none above threshold")

    # trend correlation
    print(f"\n  TREND (does push size predict timing response?):")
    for leg in args.legs:
        leg_results = [r for r in results if r["leg"] == leg]
        if len(leg_results) < 3:
            continue
        deltas_arr = np.array([r["delta_deg"] for r in leg_results])
        dt_arr = np.array([abs(r["push_stats"]["all_mean_ns"] - r["ref_stats"]["all_mean_ns"])
                           for r in leg_results
                           if r["push_stats"] and r["ref_stats"]])
        if len(deltas_arr) == len(dt_arr) and len(dt_arr) > 2:
            corr = np.corrcoef(np.log10(deltas_arr + 1e-9), dt_arr)[0, 1]
            print(f"    Leg {leg}: corr(log(delta), |dt_change|) = {corr:.4f}")

    print(f"\n  Data: {data_dir}")
    print(f"  Manifest: {manifest_path}")


if __name__ == "__main__":
    main()
