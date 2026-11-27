#!/usr/bin/env python3
"""inverse_push_c1_v1.py — PUSH C1: sweep c1 offset, read ALL 3 channels.

Symmetry test: same as inverse_push_v2 but sweeping C1 instead of C2.
If c2 offset modulates c1, does c1 offset modulate c2?

Bench: all coils shielded+grounded, 14", asymmetric.
Drive: single-tone 16 Hz sweet spot (TM 0, M=3, TD 100, K=0).

Sweep c1 offset: -180 to +180 in 15 steps (25 points).
Each step: 45s measurement + 5s settle.
Baseline: 45s drive-off before and after.

Report c0, c1, c2 at every step. No channel suppressed.
"""
import argparse, json, time, sys
from pathlib import Path
from datetime import datetime, timezone

try:
    import serial
except ImportError:
    sys.exit("pip install pyserial")
try:
    import numpy as np
except ImportError:
    sys.exit("pip install numpy")


DRIVE_FREQ = 16
LOCKIN_FREQS = list(range(1, 21))
STEP_DURATION = 45
SETTLE_TIME = 5
OFFSETS = list(range(-180, 181, 15))  # 25 points


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def stop_drive(ser):
    cmd(ser, "x", 0.5)
    time.sleep(0.3)


def start_drive(ser, c1_offset):
    stop_drive(ser)
    cmd(ser, "TD 100", 0.2)
    cmd(ser, "TM 0", 0.2)
    cmd(ser, "M 3", 0.2)
    cmd(ser, "K 0", 0.2)
    cmd(ser, "O 0 0", 0.2)
    cmd(ser, f"O 1 {c1_offset}", 0.2)
    cmd(ser, "O 2 0", 0.2)
    cmd(ser, f"L {DRIVE_FREQ}", 0.8)
    deadline = time.time() + 2.0
    while time.time() < deadline:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"hdr"'):
                break
        time.sleep(0.01)


def collect_samples(ser, duration_s, label=""):
    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)
    ser.reset_input_buffer()
    samples = []
    t0 = time.time()
    last_print = t0
    while time.time() - t0 < duration_s:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    s = json.loads(line)
                    s["_wall"] = time.time() - t0
                    samples.append(s)
                except (json.JSONDecodeError, KeyError):
                    pass
        else:
            time.sleep(0.0003)
        now = time.time()
        if now - last_print >= 15:
            print(f"      {label} {now - t0:.0f}s / {duration_s}s ({len(samples)} samples)")
            last_print = now
    ser.write(b"g\n")
    time.sleep(0.1)
    ser.read(ser.in_waiting)
    return samples


def fast_lockin(samples, freq_hz, channel):
    if len(samples) < 50:
        return 0.0, 0.0
    vals = np.array([s["ch"][channel] for s in samples], dtype=np.float64)
    t_us = np.array([s["t_us"] for s in samples], dtype=np.float64)
    t_s = t_us / 1e6
    vals = vals - np.mean(vals)
    cos_ref = np.cos(2 * np.pi * freq_hz * t_s)
    sin_ref = np.sin(2 * np.pi * freq_hz * t_s)
    I = 2 * np.mean(vals * cos_ref)
    Q = 2 * np.mean(vals * sin_ref)
    amp = np.sqrt(I**2 + Q**2)
    phi = np.degrees(np.arctan2(Q, I))
    return float(amp), float(phi)


def analyze(samples):
    if len(samples) < 200:
        return {"error": "too few", "n_samples": len(samples)}
    r = {"n_samples": len(samples)}
    for ci in range(3):
        vals = np.array([s["ch"][ci] for s in samples], dtype=np.float64)
        r[f"c{ci}_mean"] = round(float(np.mean(vals)), 1)
        r[f"c{ci}_std"] = round(float(np.std(vals)), 1)
    for freq in LOCKIN_FREQS:
        for ci in range(3):
            amp, phi = fast_lockin(samples, freq, ci)
            r[f"c{ci}_amp_{freq}hz"] = round(amp, 2)
            r[f"c{ci}_phi_{freq}hz"] = round(phi, 2)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--bench-note", default="ALL coils shielded+grounded, 14in, asymmetric")
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"inverse_push_c1_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    n_steps = len(OFFSETS)
    total_time = 2 * 45 + n_steps * (STEP_DURATION + SETTLE_TIME)

    print()
    print("=" * 70)
    print("  INVERSE PUSH C1 v1 — SYMMETRY TEST: PUSH C1, READ C2")
    print(f"  Bench: {args.bench_note}")
    print(f"  Drive: single-tone {DRIVE_FREQ} Hz, TM 0, M=3, TD 100")
    print(f"  c1 offset: {OFFSETS[0]} to {OFFSETS[-1]} in 15 steps ({n_steps} points)")
    print(f"  c2 offset: FIXED at 0")
    print(f"  Each step: {STEP_DURATION}s + {SETTLE_TIME}s settle")
    print(f"  Baselines: 45s drive-off before + after")
    print(f"  Total: {total_time}s ({total_time/60:.1f} min)")
    print(f"  Output: {data_dir}")
    print("=" * 70)

    if not args.no_prompt:
        input("\n  Press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    # === BASELINE PRE ===
    print(f"\n  BASELINE PRE (drive off, 45s)...")
    stop_drive(ser)
    time.sleep(2.0)
    bl_pre_samples = collect_samples(ser, 45, "bl_pre")
    bl_pre = analyze(bl_pre_samples)
    for ci in range(3):
        print(f"    c{ci}: std={bl_pre[f'c{ci}_std']:.0f}, 16Hz={bl_pre[f'c{ci}_amp_16hz']:.1f}")

    # === SWEEP ===
    print(f"\n  SWEEPING c1 offset: {n_steps} steps...")
    sweep = []
    for si, offset in enumerate(OFFSETS):
        print(f"\n  [{si+1}/{n_steps}] c1 @ {offset}:")
        start_drive(ser, offset)
        time.sleep(3.0)
        samples = collect_samples(ser, STEP_DURATION, f"c1@{offset}")
        result = analyze(samples)
        result["c1_offset_deg"] = offset
        sweep.append(result)

        for ci in range(3):
            amp16 = result.get(f"c{ci}_amp_16hz", 0)
            phi16 = result.get(f"c{ci}_phi_16hz", 0)
            std = result.get(f"c{ci}_std", 0)
            bb = np.mean([result.get(f"c{ci}_amp_{f}hz", 0) for f in range(1, 11)])
            print(f"    c{ci}: std={std:.0f}, 16Hz={amp16:.1f} @{phi16:.1f}, bb={bb:.1f}")

        stop_drive(ser)
        time.sleep(SETTLE_TIME)

    # === BASELINE POST ===
    print(f"\n  BASELINE POST (drive off, 45s)...")
    stop_drive(ser)
    time.sleep(2.0)
    bl_post_samples = collect_samples(ser, 45, "bl_post")
    bl_post = analyze(bl_post_samples)
    for ci in range(3):
        print(f"    c{ci}: std={bl_post[f'c{ci}_std']:.0f}, 16Hz={bl_post[f'c{ci}_amp_16hz']:.1f}")

    ser.close()

    # === RESULTS TABLE ===
    print(f"\n{'='*70}")
    print("  INVERSE PUSH C1 v1 — FULL RESULTS")
    print(f"{'='*70}")

    print(f"\n  {'c1_off':>6}  |  {'c0_std':>7} {'c0_16Hz':>8} {'c0_phi':>7} {'c0_bb':>7}  |  "
          f"{'c1_std':>7} {'c1_16Hz':>8} {'c1_phi':>7} {'c1_bb':>7}  |  "
          f"{'c2_std':>7} {'c2_16Hz':>8} {'c2_phi':>7}")
    print(f"  " + "-" * 110)

    for r in sweep:
        off = r["c1_offset_deg"]
        row = f"  {off:>6}  |"
        for ci in range(3):
            std = r.get(f"c{ci}_std", 0)
            a16 = r.get(f"c{ci}_amp_16hz", 0)
            p16 = r.get(f"c{ci}_phi_16hz", 0)
            bb = np.mean([r.get(f"c{ci}_amp_{f}hz", 0) for f in range(1, 11)])
            if ci < 2:
                row += f"  {std:>7.0f} {a16:>8.1f} {p16:>7.1f} {bb:>7.1f}  |"
            else:
                row += f"  {std:>7.0f} {a16:>8.1f} {p16:>7.1f}"
        print(row)

    # === KEY METRICS ===
    print(f"\n{'='*70}")
    print("  KEY METRICS — SYMMETRY CHECK")
    print(f"{'='*70}")
    print(f"  (Compare to push-c2 v2: c1 std ranged 1385-3346, ratio 2.42x)")

    for ci in range(3):
        stds = [r[f"c{ci}_std"] for r in sweep]
        a16s = [r[f"c{ci}_amp_16hz"] for r in sweep]
        bbs = [np.mean([r[f"c{ci}_amp_{f}hz"] for f in range(1, 11)]) for r in sweep]

        min_std_i = np.argmin(stds)
        max_std_i = np.argmax(stds)
        min_a16_i = np.argmin(a16s)
        max_a16_i = np.argmax(a16s)

        bl_std = (bl_pre[f"c{ci}_std"] + bl_post[f"c{ci}_std"]) / 2

        print(f"\n  c{ci} (baseline std={bl_std:.0f}):")
        print(f"    std range:   {min(stds):.0f} @ {OFFSETS[min_std_i]}  —  {max(stds):.0f} @ {OFFSETS[max_std_i]}  "
              f"(ratio {max(stds)/max(min(stds),1):.2f}x)")
        print(f"    16Hz range:  {min(a16s):.1f} @ {OFFSETS[min_a16_i]}  —  {max(a16s):.1f} @ {OFFSETS[max_a16_i]}")
        print(f"    bb range:    {min(bbs):.1f}  —  {max(bbs):.1f}")

    # === PHASE TRACKING ===
    print(f"\n{'='*70}")
    print("  PHASE TRACKING — does c2 phase track c1 commanded offset?")
    print(f"{'='*70}")
    print(f"  {'c1_cmd':>6}  {'c0_phi':>7}  {'c1_phi':>7}  {'c2_phi':>7}  {'c2-c1_cmd':>10}")
    for r in sweep:
        off = r["c1_offset_deg"]
        c0p = r["c0_phi_16hz"]
        c1p = r["c1_phi_16hz"]
        c2p = r["c2_phi_16hz"]
        delta = ((c2p - off + 180) % 360) - 180
        print(f"  {off:>6}  {c0p:>7.1f}  {c1p:>7.1f}  {c2p:>7.1f}  {delta:>10.1f}")

    print(f"\n{'='*70}")

    # === SAVE ===
    save = {
        "manifest": {
            "script": "inverse_push_c1_v1.py", "version": "1.0", "timestamp": ts,
            "firmware": fw, "port": args.port,
            "bench_note": args.bench_note,
            "drive_freq_hz": DRIVE_FREQ, "drive_mode": "single-tone TM 0",
            "drive_params": "M=3, TD=100, K=0, c2_offset=0",
            "c1_offsets_deg": OFFSETS,
            "step_duration_s": STEP_DURATION, "settle_s": SETTLE_TIME,
            "lockin_freqs": LOCKIN_FREQS,
        },
        "baseline_pre": bl_pre,
        "baseline_post": bl_post,
        "sweep": sweep,
    }
    out = data_dir / "inverse_push_c1_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)
    print(f"\n  Data: {data_dir}")
    print(f"{'='*70}")


if __name__ == "__main__":
    main()
