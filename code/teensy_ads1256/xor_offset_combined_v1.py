#!/usr/bin/env python3
"""xor_offset_combined_v1.py — XOR TWO-TONE DRIVE + NEGATIVE OFFSET FORCING.

Combines the two findings:
  1. Two-tone XOR drive brings c2 back from the dead (state-independent)
  2. Negative offsets trigger sporadic all-three-in with c1-c2 phase-lock

Design:
  - XOR drive: L 16, T 20 (canonical), TM 1, M 3, K 0, TD 100
  - Lock-in at diff = 4 Hz (sum = 36 Hz, above 24 Hz gate, skipped)
  - Sweep negative offsets on c2, then c1, then both simultaneously

Usage:
  python xor_offset_combined_v1.py --port COM10 [--duration 10] [--reps 5]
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


LO_FREQ = 16
HI_FREQ = 20
DIFF_FREQ = HI_FREQ - LO_FREQ  # 4 Hz — lock-in target

NEGATIVE_OFFSETS = [-180, -135, -90, -45]

CONDITIONS = [
    {"label": "baseline", "c0": 0, "c1": 0, "c2": 0},
    # c2 forced negative, others at 0
    {"label": "c2@-180", "c0": 0, "c1": 0, "c2": -180},
    {"label": "c2@-135", "c0": 0, "c1": 0, "c2": -135},
    {"label": "c2@-90",  "c0": 0, "c1": 0, "c2": -90},
    {"label": "c2@-45",  "c0": 0, "c1": 0, "c2": -45},
    # c1 forced negative, others at 0
    {"label": "c1@-180", "c0": 0, "c1": -180, "c2": 0},
    {"label": "c1@-135", "c0": 0, "c1": -135, "c2": 0},
    {"label": "c1@-90",  "c0": 0, "c1": -90,  "c2": 0},
    {"label": "c1@-45",  "c0": 0, "c1": -45,  "c2": 0},
    # Both c1 and c2 forced negative simultaneously
    {"label": "c1@-135+c2@-90",  "c0": 0, "c1": -135, "c2": -90},
    {"label": "c1@-90+c2@-90",   "c0": 0, "c1": -90,  "c2": -90},
    {"label": "c1@-135+c2@-135", "c0": 0, "c1": -135, "c2": -135},
    {"label": "c1@-135+c2@-45",  "c0": 0, "c1": -135, "c2": -45},
    {"label": "c1@-90+c2@-45",   "c0": 0, "c1": -90,  "c2": -45},
    {"label": "c1@-45+c2@-90",   "c0": 0, "c1": -45,  "c2": -90},
]

BASE_SEQ = [
    ("x",       0.5),
    ("TD 100",  0.2),
    ("TM 1",    0.2),   # XOR mode
    ("M 3",     0.2),
    ("K 0",     0.2),
]


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def configure_xor_drive(ser, c0_off, c1_off, c2_off):
    for c, w in BASE_SEQ:
        cmd(ser, c, w)
    cmd(ser, f"O 0 {c0_off}", 0.2)
    cmd(ser, f"O 1 {c1_off}", 0.2)
    cmd(ser, f"O 2 {c2_off}", 0.2)
    cmd(ser, f"T {HI_FREQ}", 0.2)
    cmd(ser, f"L {LO_FREQ}", 0.8)
    deadline = time.time() + 2.0
    while time.time() < deadline:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"hdr"'):
                break
        time.sleep(0.01)


def collect_streaming(ser, duration_s):
    samples = []
    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)
    ser.reset_input_buffer()
    t0 = time.time()
    while time.time() - t0 < duration_s:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    samples.append(json.loads(line))
                except (json.JSONDecodeError, KeyError):
                    pass
        else:
            time.sleep(0.0003)
    ser.write(b"g\n")
    time.sleep(0.05)
    ser.read(ser.in_waiting)
    return samples


def lockin(samples, freq_hz, channel):
    if len(samples) < 200:
        return 0.0, 0.0, 0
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
    return float(amp), float(phi), len(vals)


def circ_stats(phis_deg):
    rad = np.deg2rad(phis_deg)
    ms = np.mean(np.sin(rad))
    mc = np.mean(np.cos(rad))
    mean_deg = np.rad2deg(np.arctan2(ms, mc))
    R = np.sqrt(ms**2 + mc**2)
    std_deg = np.rad2deg(np.sqrt(-2 * np.log(R))) if R > 0.001 else 180.0
    return float(mean_deg), float(std_deg), float(R)


def main():
    ap = argparse.ArgumentParser(
        description="XOR two-tone + negative offset combined experiment")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=10)
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"xor_offset_combined_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    n_cond = len(CONDITIONS)
    total = n_cond * args.reps * (args.duration + 5)

    print()
    print("=" * 78)
    print("  XOR + NEGATIVE OFFSET COMBINED v1")
    print(f"  Drive: XOR two-tone L={LO_FREQ} Hz, T={HI_FREQ} Hz (TM 1)")
    print(f"  Lock-in at diff = {DIFF_FREQ} Hz")
    print(f"  Conditions: {n_cond}")
    print(f"    1 baseline (all offsets 0)")
    print(f"    4 c2 negative (-180 to -45)")
    print(f"    4 c1 negative (-180 to -45)")
    print(f"    6 combined (c1+c2 both negative)")
    print("=" * 78)
    print(f"  Duration: {args.duration}s x {args.reps} reps per condition")
    print(f"  Est. time: {total:.0f}s ({total/60:.1f} min)")
    print(f"  Output: {data_dir}")
    print("=" * 78)

    if not args.no_prompt:
        input("\n  Press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    # Noise baseline
    print("\n  NOISE BASELINE (drive OFF, 5s)...")
    cmd(ser, "x", 0.5)
    time.sleep(1)
    noise_samples = collect_streaming(ser, 5)
    noise = {}
    for ci in range(3):
        vals = np.array([s["ch"][ci] for s in noise_samples], dtype=np.float64)
        noise[f"c{ci}"] = {"std": round(float(np.std(vals)), 1)}
    print(f"    {len(noise_samples)} samples")
    for ci in range(3):
        print(f"    c{ci}: std={noise[f'c{ci}']['std']:.0f}")

    all_data = {}

    for ci_cond, cond in enumerate(CONDITIONS):
        label = cond["label"]
        c0_off = cond["c0"]
        c1_off = cond["c1"]
        c2_off = cond["c2"]

        print(f"\n  === [{ci_cond+1}/{n_cond}] {label}"
              f" (c0={c0_off:+d}, c1={c1_off:+d}, c2={c2_off:+d}) ===")

        all_data[label] = {
            "reps": [], "c0_offset": c0_off,
            "c1_offset": c1_off, "c2_offset": c2_off,
        }
        engaged_count = 0

        for rep in range(args.reps):
            configure_xor_drive(ser, c0_off, c1_off, c2_off)
            time.sleep(2.0)
            print(f"    Rep {rep+1}/{args.reps}...", end="", flush=True)
            samples = collect_streaming(ser, args.duration)

            rep_result = {"n": len(samples)}
            for ci in range(3):
                amp, phi, n = lockin(samples, DIFF_FREQ, ci)
                rep_result[f"c{ci}"] = {
                    "amp": round(amp, 2), "phi": round(phi, 2)}
            all_data[label]["reps"].append(rep_result)

            amps = [rep_result[f"c{ci}"]["amp"] for ci in range(3)]
            phis = [rep_result[f"c{ci}"]["phi"] for ci in range(3)]

            # Detect all-three-in: all channels > 50 counts
            all_in = all(a > 50 for a in amps)
            if all_in:
                engaged_count += 1

            # Phase spread between c1 and c2
            c1c2_spread = abs(np.degrees(np.arctan2(
                np.sin(np.deg2rad(phis[1]) - np.deg2rad(phis[2])),
                np.cos(np.deg2rad(phis[1]) - np.deg2rad(phis[2])))))

            marker = " *** ALL IN ***" if all_in else ""
            print(f" {len(samples)}  c0={amps[0]:7.0f}  c1={amps[1]:7.0f}"
                  f"  c2={amps[2]:7.0f}"
                  f"  c1-c2={c1c2_spread:5.1f}"
                  f"  phi: {phis[0]:+6.1f} {phis[1]:+6.1f} {phis[2]:+6.1f}"
                  f"{marker}")
            cmd(ser, "x", 0.5)
            time.sleep(0.5)

        print(f"    -> Engaged: {engaged_count}/{args.reps}")

    ser.close()

    # === SUMMARY ===
    print("\n" + "=" * 90)
    print("  XOR + NEGATIVE OFFSET COMBINED — RESULTS")
    print("=" * 90)

    print(f"\n  {'condition':<24}  {'engaged':>8}  {'c0 amp':>10}"
          f"  {'c1 amp':>10}  {'c2 amp':>10}  {'c1-c2 spr':>10}")
    print("  " + "-" * 82)

    for cond in CONDITIONS:
        label = cond["label"]
        reps = all_data[label]["reps"]

        engaged = 0
        spreads = []
        for r in reps:
            a = [r[f"c{ci}"]["amp"] for ci in range(3)]
            if all(x > 50 for x in a):
                engaged += 1
            p1 = np.deg2rad(r["c1"]["phi"])
            p2 = np.deg2rad(r["c2"]["phi"])
            sp = abs(np.degrees(np.arctan2(np.sin(p1-p2), np.cos(p1-p2))))
            spreads.append(sp)

        c0m = np.mean([r["c0"]["amp"] for r in reps])
        c0s = np.std([r["c0"]["amp"] for r in reps])
        c1m = np.mean([r["c1"]["amp"] for r in reps])
        c1s = np.std([r["c1"]["amp"] for r in reps])
        c2m = np.mean([r["c2"]["amp"] for r in reps])
        c2s = np.std([r["c2"]["amp"] for r in reps])
        avg_sp = np.mean(spreads)

        bar = "█" * engaged + "░" * (args.reps - engaged)
        print(f"  {label:<24}  {engaged}/{args.reps} {bar}"
              f"  {c0m:7.0f}±{c0s:<4.0f}"
              f"  {c1m:7.0f}±{c1s:<4.0f}"
              f"  {c2m:7.0f}±{c2s:<4.0f}"
              f"  {avg_sp:6.1f}°")

    # Compare: XOR baseline vs single-tone baseline
    bl = all_data["baseline"]["reps"]
    bl_c1 = np.mean([r["c1"]["amp"] for r in bl])
    bl_c2 = np.mean([r["c2"]["amp"] for r in bl])
    print(f"\n  XOR baseline: c1={bl_c1:.0f}, c2={bl_c2:.0f}"
          f"  (single-tone was c1~27, c2~3.5)")

    # Best conditions
    print("\n  TOP CONDITIONS by engagement rate:")
    scored = []
    for cond in CONDITIONS:
        label = cond["label"]
        reps = all_data[label]["reps"]
        eng = sum(1 for r in reps
                  if all(r[f"c{ci}"]["amp"] > 50 for ci in range(3)))
        c1m = np.mean([r["c1"]["amp"] for r in reps])
        c2m = np.mean([r["c2"]["amp"] for r in reps])
        scored.append((eng, c1m + c2m, label))
    scored.sort(reverse=True)
    for eng, total_amp, label in scored[:5]:
        print(f"    {label:<24}  engaged={eng}/{args.reps}"
              f"  c1+c2={total_amp:.0f}")

    # Save
    save = {
        "manifest": {
            "script": "xor_offset_combined_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "lo_freq_hz": LO_FREQ,
            "hi_freq_hz": HI_FREQ,
            "diff_freq_hz": DIFF_FREQ,
            "drive_mode": "XOR two-tone TM 1, TD 100, M 3, K 0",
            "duration_s": args.duration,
            "n_reps": args.reps,
            "n_conditions": len(CONDITIONS),
            "conditions": CONDITIONS,
            "note": "Combined XOR two-tone drive with negative phase offsets. "
                    "Tests whether XOR revival + negative offset forcing "
                    "achieves both c2 revival AND c1-c2 phase-lock.",
        },
        "noise_baseline": noise,
        "per_condition_per_rep": {k: v for k, v in all_data.items()},
    }

    out = data_dir / "xor_offset_combined_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 90)


if __name__ == "__main__":
    main()
