#!/usr/bin/env python3
"""signal_hunt_v1.py — FIND THE SIGNAL through shielded coils.

Bench: all 3 coils aluminum shielded+grounded, 14" separation, asymmetric.
NOT a kill test. We are LOOKING for coupling.

4 phases, run in sequence:

  Phase 1: FREQUENCY SWEEP — single-tone 1-20 Hz, 20s each, offsets 0.
           Where does coupling show up? Which frequencies light up c1/c2?

  Phase 2: TWO-TONE XOR — canonical L=16, T=20, TM 1, 60s, offsets 0.
           Does XOR produce anything different from single-tone?

  Phase 3: XOR + CONDUIT OFFSETS — same XOR but c1@-90, c2@-45.
           Does the conduit recipe change anything?

  Phase 4: INVERSE PUSH — drive at sweet spot 16 Hz, then push c2
           through offset sweep (-180 to +180 in 45° steps).
           Does pushing c2 change what c1 reads? This is the inverse
           amplification test.

Each phase: collect, lock-in at drive freq + broadband, report per-channel.
"""
import argparse, json, time, sys, math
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


LOCKIN_FREQS = list(range(1, 21))


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def stop_drive(ser):
    cmd(ser, "x", 0.5)
    time.sleep(0.3)


def start_single_tone(ser, freq, m=3, td=100, k=0, offsets=None):
    stop_drive(ser)
    cmd(ser, f"TD {td}", 0.2)
    cmd(ser, f"TM 0", 0.2)
    cmd(ser, f"M {m}", 0.2)
    cmd(ser, f"K {k}", 0.2)
    if offsets:
        for ch, deg in offsets.items():
            cmd(ser, f"O {ch} {deg}", 0.2)
    else:
        cmd(ser, "O 0 0", 0.2)
        cmd(ser, "O 1 0", 0.2)
        cmd(ser, "O 2 0", 0.2)
    cmd(ser, f"L {freq}", 0.8)
    wait_for_header(ser)


def start_xor(ser, lo, hi, m=3, td=100, k=0, offsets=None):
    stop_drive(ser)
    cmd(ser, f"TD {td}", 0.2)
    cmd(ser, f"TM 1", 0.2)
    cmd(ser, f"M {m}", 0.2)
    cmd(ser, f"K {k}", 0.2)
    if offsets:
        for ch, deg in offsets.items():
            cmd(ser, f"O {ch} {deg}", 0.2)
    else:
        cmd(ser, "O 0 0", 0.2)
        cmd(ser, "O 1 0", 0.2)
        cmd(ser, "O 2 0", 0.2)
    cmd(ser, f"T {hi}", 0.2)
    cmd(ser, f"L {lo}", 0.8)
    wait_for_header(ser)


def wait_for_header(ser):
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
        if now - last_print >= 10:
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
        return {"error": "too few", "n": len(samples)}
    r = {"n_samples": len(samples)}
    for ci in range(3):
        vals = np.array([s["ch"][ci] for s in samples], dtype=np.float64)
        r[f"c{ci}_mean"] = round(float(np.mean(vals)), 1)
        r[f"c{ci}_std"] = round(float(np.std(vals)), 1)
        r[f"c{ci}_min"] = round(float(np.min(vals)), 1)
        r[f"c{ci}_max"] = round(float(np.max(vals)), 1)
    for freq in LOCKIN_FREQS:
        for ci in range(3):
            amp, phi = fast_lockin(samples, freq, ci)
            r[f"c{ci}_amp_{freq}hz"] = round(amp, 2)
            r[f"c{ci}_phi_{freq}hz"] = round(phi, 2)
    return r


def print_summary(result, highlight_freqs=None):
    for ci in range(3):
        std = result.get(f"c{ci}_std", 0)
        line = f"    c{ci}: std={std:.0f}"
        if highlight_freqs:
            for f in highlight_freqs:
                amp = result.get(f"c{ci}_amp_{f}hz", 0)
                line += f"  {f}Hz={amp:.1f}"
        else:
            bb = np.mean([result.get(f"c{ci}_amp_{f}hz", 0) for f in range(1, 11)])
            line += f"  bb(1-10)={bb:.1f}"
            amp16 = result.get(f"c{ci}_amp_16hz", 0)
            line += f"  16Hz={amp16:.1f}"
        print(line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--bench-note", default="ALL coils shielded+grounded, 14in, asymmetric")
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"signal_hunt_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    print()
    print("=" * 70)
    print("  SIGNAL HUNT v1 — FIND THE COUPLING")
    print(f"  Bench: {args.bench_note}")
    print("  Phase 1: Freq sweep 1-20 Hz (20s each = ~7 min)")
    print("  Phase 2: XOR two-tone L=16 T=20 (60s)")
    print("  Phase 3: XOR + conduit offsets c1@-90 c2@-45 (60s)")
    print("  Phase 4: Inverse push — sweep c2 offset (9 steps × 20s = ~3 min)")
    print(f"  Total: ~12 min")
    print(f"  Output: {data_dir}")
    print("=" * 70)

    if not args.no_prompt:
        input("\n  Press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    all_results = {"manifest": {
        "script": "signal_hunt_v1.py", "timestamp": ts, "firmware": fw,
        "bench_note": args.bench_note, "port": args.port,
    }}

    # === PHASE 0: BASELINE (drive off) ===
    print(f"\n{'='*70}")
    print("  PHASE 0: BASELINE — drive off, 30s")
    print(f"{'='*70}")
    stop_drive(ser)
    time.sleep(2.0)
    baseline_samples = collect_samples(ser, 30, "baseline")
    baseline = analyze(baseline_samples)
    all_results["baseline"] = baseline
    print(f"    {baseline['n_samples']} samples")
    print_summary(baseline)

    # === PHASE 1: FREQUENCY SWEEP ===
    print(f"\n{'='*70}")
    print("  PHASE 1: FREQUENCY SWEEP — single-tone 1-20 Hz, 20s each")
    print(f"{'='*70}")
    freq_sweep = []
    for freq in range(1, 21):
        print(f"\n  {freq} Hz:")
        start_single_tone(ser, freq)
        time.sleep(3.0)
        samples = collect_samples(ser, 20, f"{freq}Hz")
        result = analyze(samples)
        result["freq_hz"] = freq
        freq_sweep.append(result)
        print_summary(result, highlight_freqs=[freq])
        stop_drive(ser)
        time.sleep(2.0)

    all_results["phase1_freq_sweep"] = freq_sweep

    print(f"\n  FREQ SWEEP SUMMARY — c1 amplitude at each drive frequency:")
    print(f"  {'Freq':>4}  {'c1_at_drive':>12}  {'c1_bb':>8}  {'c2_at_drive':>12}  {'c2_bb':>8}")
    for r in freq_sweep:
        f = r["freq_hz"]
        c1_at = r.get(f"c1_amp_{f}hz", 0)
        c2_at = r.get(f"c2_amp_{f}hz", 0)
        c1_bb = np.mean([r.get(f"c1_amp_{ff}hz", 0) for ff in range(1, 11)])
        c2_bb = np.mean([r.get(f"c2_amp_{ff}hz", 0) for ff in range(1, 11)])
        marker = " ***" if c1_at > 20 else ""
        print(f"  {f:>4}  {c1_at:>12.1f}  {c1_bb:>8.1f}  {c2_at:>12.1f}  {c2_bb:>8.1f}{marker}")

    # === PHASE 2: XOR TWO-TONE, NO OFFSETS ===
    print(f"\n{'='*70}")
    print("  PHASE 2: XOR TWO-TONE — L=16, T=20, TM 1, offsets 0, 60s")
    print(f"{'='*70}")
    start_xor(ser, 16, 20)
    time.sleep(3.0)
    xor_samples = collect_samples(ser, 60, "XOR")
    xor_result = analyze(xor_samples)
    all_results["phase2_xor_no_offsets"] = xor_result
    print(f"    {xor_result['n_samples']} samples")
    print_summary(xor_result, highlight_freqs=[4, 16, 20])
    stop_drive(ser)
    time.sleep(3.0)

    # === PHASE 3: XOR + CONDUIT OFFSETS ===
    print(f"\n{'='*70}")
    print("  PHASE 3: XOR + CONDUIT — L=16, T=20, TM 1, c1@-90 c2@-45, 60s")
    print(f"{'='*70}")
    start_xor(ser, 16, 20, offsets={1: -90, 2: -45})
    time.sleep(3.0)
    conduit_samples = collect_samples(ser, 60, "conduit")
    conduit_result = analyze(conduit_samples)
    all_results["phase3_xor_conduit"] = conduit_result
    print(f"    {conduit_result['n_samples']} samples")
    print_summary(conduit_result, highlight_freqs=[4, 16, 20])
    stop_drive(ser)
    time.sleep(3.0)

    # === PHASE 4: INVERSE PUSH — sweep c2 offset ===
    print(f"\n{'='*70}")
    print("  PHASE 4: INVERSE PUSH — drive 16 Hz, sweep c2 offset, read c1")
    print("  Offsets: -180, -135, -90, -45, 0, 45, 90, 135, 180")
    print(f"{'='*70}")
    push_offsets = [-180, -135, -90, -45, 0, 45, 90, 135, 180]
    push_results = []
    for offset in push_offsets:
        print(f"\n  c2 @ {offset}°:")
        start_single_tone(ser, 16, offsets={0: 0, 1: 0, 2: offset})
        time.sleep(3.0)
        samples = collect_samples(ser, 20, f"c2@{offset}")
        result = analyze(samples)
        result["c2_offset_deg"] = offset
        push_results.append(result)
        c1_16 = result.get("c1_amp_16hz", 0)
        c1_phi = result.get("c1_phi_16hz", 0)
        c1_std = result.get("c1_std", 0)
        c2_16 = result.get("c2_amp_16hz", 0)
        c2_phi = result.get("c2_phi_16hz", 0)
        print(f"    c1: 16Hz={c1_16:.1f} phi={c1_phi:.1f}°  std={c1_std:.0f}")
        print(f"    c2: 16Hz={c2_16:.1f} phi={c2_phi:.1f}°")
        stop_drive(ser)
        time.sleep(2.0)

    all_results["phase4_inverse_push"] = push_results

    print(f"\n  INVERSE PUSH SUMMARY — c1 response to c2 offset:")
    print(f"  {'c2_off':>6}  {'c1_16Hz':>8}  {'c1_phi':>8}  {'c1_std':>8}  {'c2_16Hz':>8}  {'c2_phi':>8}")
    for r in push_results:
        off = r["c2_offset_deg"]
        print(f"  {off:>6}  {r.get('c1_amp_16hz',0):>8.1f}  {r.get('c1_phi_16hz',0):>8.1f}  "
              f"{r.get('c1_std',0):>8.0f}  {r.get('c2_amp_16hz',0):>8.1f}  {r.get('c2_phi_16hz',0):>8.1f}")

    ser.close()

    # === FINAL SUMMARY ===
    print(f"\n{'='*70}")
    print("  SIGNAL HUNT — FINAL SUMMARY")
    print(f"{'='*70}")

    bl_c1_std = baseline.get("c1_std", 1)
    bl_c2_std = baseline.get("c2_std", 1)

    print(f"\n  Baseline (drive off): c1_std={bl_c1_std:.0f}, c2_std={bl_c2_std:.0f}")

    print(f"\n  Phase 1 peaks (c1 std / baseline):")
    for r in freq_sweep:
        f = r["freq_hz"]
        ratio = r.get("c1_std", 0) / bl_c1_std if bl_c1_std > 0 else 0
        if ratio > 1.5:
            print(f"    {f} Hz: c1_std={r['c1_std']:.0f} ({ratio:.1f}×)")

    xor_ratio = xor_result.get("c1_std", 0) / bl_c1_std if bl_c1_std > 0 else 0
    cond_ratio = conduit_result.get("c1_std", 0) / bl_c1_std if bl_c1_std > 0 else 0
    print(f"\n  Phase 2 (XOR no offsets):  c1_std={xor_result.get('c1_std',0):.0f} ({xor_ratio:.1f}×)")
    print(f"  Phase 3 (XOR + conduit):  c1_std={conduit_result.get('c1_std',0):.0f} ({cond_ratio:.1f}×)")

    push_c1_stds = [r.get("c1_std", 0) for r in push_results]
    push_range = max(push_c1_stds) - min(push_c1_stds)
    print(f"\n  Phase 4 (inverse push):  c1_std range = {min(push_c1_stds):.0f} - {max(push_c1_stds):.0f} (span {push_range:.0f})")
    best_push = push_results[np.argmax(push_c1_stds)]
    print(f"    Best c2 offset: {best_push['c2_offset_deg']}° → c1_std={best_push['c1_std']:.0f}")

    print(f"\n{'='*70}")

    out = data_dir / "signal_hunt_v1.json"
    with open(out, "w") as fh:
        json.dump(all_results, fh, indent=2, default=str)
    print(f"\n  Data: {data_dir}")
    print(f"{'='*70}")


if __name__ == "__main__":
    main()
