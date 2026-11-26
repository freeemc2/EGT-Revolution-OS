#!/usr/bin/env python3
"""xor_offset_fine_grid_v1.py — FINE GRID AROUND THE 5/5 WINNER.

The combined experiment found c1@-90 + c2@-45 = 5/5 ALL IN under XOR drive.
This script maps the engagement landscape around that peak:
  - c1: -110 to -70 in 10° steps (5 values)
  - c2:  -65 to -25 in 10° steps (5 values)
  - 5×5 = 25 grid points + 1 baseline = 26 conditions

Drive: XOR two-tone L=16, T=20 (canonical), TM 1.
Lock-in at diff = 4 Hz.

Usage:
  python xor_offset_fine_grid_v1.py --port COM10 [--duration 10] [--reps 3]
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
DIFF_FREQ = HI_FREQ - LO_FREQ  # 4 Hz

C1_OFFSETS = list(range(-110, -65, 10))  # -110, -100, -90, -80, -70
C2_OFFSETS = list(range(-65, -20, 10))   # -65, -55, -45, -35, -25

BASE_SEQ = [
    ("x",       0.5),
    ("TD 100",  0.2),
    ("TM 1",    0.2),
    ("M 3",     0.2),
    ("K 0",     0.2),
]


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def configure_xor_drive(ser, c1_off, c2_off):
    for c, w in BASE_SEQ:
        cmd(ser, c, w)
    cmd(ser, "O 0 0", 0.2)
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


def main():
    ap = argparse.ArgumentParser(
        description="Fine grid sweep around XOR+offset winner (c1@-90, c2@-45)")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=10)
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"xor_offset_fine_grid_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    grid = [(c1, c2) for c1 in C1_OFFSETS for c2 in C2_OFFSETS]
    n_cond = 1 + len(grid)
    total = n_cond * args.reps * (args.duration + 5)

    print()
    print("=" * 78)
    print("  XOR OFFSET FINE GRID v1 — ENGAGEMENT PEAK MAPPING")
    print(f"  Drive: XOR two-tone L={LO_FREQ} Hz, T={HI_FREQ} Hz (TM 1)")
    print(f"  Lock-in at diff = {DIFF_FREQ} Hz")
    print(f"  c1 offsets: {C1_OFFSETS}")
    print(f"  c2 offsets: {C2_OFFSETS}")
    print(f"  Grid: {len(C1_OFFSETS)}x{len(C2_OFFSETS)} = {len(grid)} + 1 baseline = {n_cond}")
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

    # Baseline: XOR with all offsets 0
    print(f"\n  === BASELINE: XOR, all offsets 0 ===")
    all_data["baseline"] = {"reps": [], "c1_offset": 0, "c2_offset": 0}
    engaged_count = 0
    for rep in range(args.reps):
        configure_xor_drive(ser, 0, 0)
        time.sleep(2.0)
        print(f"    Rep {rep+1}/{args.reps}...", end="", flush=True)
        samples = collect_streaming(ser, args.duration)
        rep_result = {"n": len(samples)}
        for ci in range(3):
            amp, phi, n = lockin(samples, DIFF_FREQ, ci)
            rep_result[f"c{ci}"] = {"amp": round(amp, 2), "phi": round(phi, 2)}
        all_data["baseline"]["reps"].append(rep_result)
        amps = [rep_result[f"c{ci}"]["amp"] for ci in range(3)]
        phis = [rep_result[f"c{ci}"]["phi"] for ci in range(3)]
        all_in = all(a > 50 for a in amps)
        if all_in:
            engaged_count += 1
        c1c2_sp = abs(np.degrees(np.arctan2(
            np.sin(np.deg2rad(phis[1]) - np.deg2rad(phis[2])),
            np.cos(np.deg2rad(phis[1]) - np.deg2rad(phis[2])))))
        marker = " *** ALL IN ***" if all_in else ""
        print(f" {len(samples)}  c0={amps[0]:7.0f}  c1={amps[1]:7.0f}"
              f"  c2={amps[2]:7.0f}  c1-c2={c1c2_sp:5.1f}°{marker}")
        cmd(ser, "x", 0.5)
        time.sleep(0.5)
    print(f"    -> Engaged: {engaged_count}/{args.reps}")

    # Grid sweep
    for gi, (c1_off, c2_off) in enumerate(grid):
        label = f"c1@{c1_off:+d}+c2@{c2_off:+d}"
        print(f"\n  === [{gi+2}/{n_cond}] {label} ===")

        all_data[label] = {
            "reps": [], "c1_offset": c1_off, "c2_offset": c2_off}
        engaged_count = 0

        for rep in range(args.reps):
            configure_xor_drive(ser, c1_off, c2_off)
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
            all_in = all(a > 50 for a in amps)
            if all_in:
                engaged_count += 1
            c1c2_sp = abs(np.degrees(np.arctan2(
                np.sin(np.deg2rad(phis[1]) - np.deg2rad(phis[2])),
                np.cos(np.deg2rad(phis[1]) - np.deg2rad(phis[2])))))
            marker = " *** ALL IN ***" if all_in else ""
            print(f" {len(samples)}  c0={amps[0]:7.0f}  c1={amps[1]:7.0f}"
                  f"  c2={amps[2]:7.0f}  c1-c2={c1c2_sp:5.1f}°{marker}")
            cmd(ser, "x", 0.5)
            time.sleep(0.5)

        print(f"    -> Engaged: {engaged_count}/{args.reps}")

    ser.close()

    # === SUMMARY: ENGAGEMENT HEATMAP ===
    print("\n" + "=" * 78)
    print("  ENGAGEMENT HEATMAP (engaged / reps)")
    print("=" * 78)

    # Header
    print(f"\n  {'c1\\c2':>8}", end="")
    for c2 in C2_OFFSETS:
        print(f"  {c2:>6}", end="")
    print()
    print("  " + "-" * (8 + 8 * len(C2_OFFSETS)))

    for c1 in C1_OFFSETS:
        print(f"  {c1:>8}", end="")
        for c2 in C2_OFFSETS:
            label = f"c1@{c1:+d}+c2@{c2:+d}"
            reps = all_data[label]["reps"]
            eng = sum(1 for r in reps
                      if all(r[f"c{ci}"]["amp"] > 50 for ci in range(3)))
            print(f"  {eng}/{args.reps}  ", end="")
        print()

    # Phase spread heatmap
    print(f"\n  PHASE SPREAD HEATMAP (mean c1-c2 degrees, engaged reps only)")
    print(f"\n  {'c1\\c2':>8}", end="")
    for c2 in C2_OFFSETS:
        print(f"  {c2:>6}", end="")
    print()
    print("  " + "-" * (8 + 8 * len(C2_OFFSETS)))

    for c1 in C1_OFFSETS:
        print(f"  {c1:>8}", end="")
        for c2 in C2_OFFSETS:
            label = f"c1@{c1:+d}+c2@{c2:+d}"
            reps = all_data[label]["reps"]
            spreads = []
            for r in reps:
                a = [r[f"c{ci}"]["amp"] for ci in range(3)]
                if all(x > 50 for x in a):
                    p1 = np.deg2rad(r["c1"]["phi"])
                    p2 = np.deg2rad(r["c2"]["phi"])
                    sp = abs(np.degrees(np.arctan2(
                        np.sin(p1-p2), np.cos(p1-p2))))
                    spreads.append(sp)
            if spreads:
                print(f"  {np.mean(spreads):5.1f}°", end="")
            else:
                print(f"     --", end="")
        print()

    # Top 5
    print(f"\n  TOP 5 by engagement rate:")
    scored = []
    for label, d in all_data.items():
        reps = d["reps"]
        eng = sum(1 for r in reps
                  if all(r[f"c{ci}"]["amp"] > 50 for ci in range(3)))
        spreads = []
        for r in reps:
            a = [r[f"c{ci}"]["amp"] for ci in range(3)]
            if all(x > 50 for x in a):
                p1 = np.deg2rad(r["c1"]["phi"])
                p2 = np.deg2rad(r["c2"]["phi"])
                sp = abs(np.degrees(np.arctan2(
                    np.sin(p1-p2), np.cos(p1-p2))))
                spreads.append(sp)
        avg_sp = np.mean(spreads) if spreads else 999.0
        c1m = np.mean([r["c1"]["amp"] for r in reps])
        c2m = np.mean([r["c2"]["amp"] for r in reps])
        scored.append((eng, -avg_sp, label, avg_sp, c1m, c2m))
    scored.sort(reverse=True)
    for eng, _, label, avg_sp, c1m, c2m in scored[:5]:
        sp_str = f"{avg_sp:.1f}°" if avg_sp < 500 else "--"
        print(f"    {label:<26}  engaged={eng}/{args.reps}"
              f"  c1={c1m:.0f}  c2={c2m:.0f}  spread={sp_str}")

    # Save
    save = {
        "manifest": {
            "script": "xor_offset_fine_grid_v1.py",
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
            "c1_offsets": C1_OFFSETS,
            "c2_offsets": C2_OFFSETS,
            "n_conditions": n_cond,
            "note": "Fine grid around winner c1@-90+c2@-45. Maps the "
                    "engagement peak shape in 10° steps.",
        },
        "noise_baseline": noise,
        "per_condition_per_rep": {k: v for k, v in all_data.items()},
    }

    out = data_dir / "xor_offset_fine_grid_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 78)


if __name__ == "__main__":
    main()
