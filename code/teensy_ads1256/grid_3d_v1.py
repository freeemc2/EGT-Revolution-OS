#!/usr/bin/env python3
"""grid_3d_v1.py — 3D OFFSET GRID: sweep ALL THREE coil offsets (c0, c1, c2).

Maps the full 3-coil interaction volume.
Bench: all coils shielded+grounded, 14", asymmetric.
Drive: single-tone 16 Hz sweet spot (TM 0, M=3, TD 100, K=0).

Grid: c0, c1, c2 each -180 to +180 in 90 steps (5 points each = 125 total).
Each point: 20s measurement + 5s settle.
Baseline: 30s drive-off before and after.

Report c0, c1, c2 at every point. No channel suppressed.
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
STEP_DURATION = 20
SETTLE_TIME = 5
OFFSETS = list(range(-180, 181, 90))  # 5 points: -180, -90, 0, 90, 180


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def stop_drive(ser):
    cmd(ser, "x", 0.5)
    time.sleep(0.3)


def start_drive(ser, c0_offset, c1_offset, c2_offset):
    stop_drive(ser)
    cmd(ser, "TD 100", 0.2)
    cmd(ser, "TM 0", 0.2)
    cmd(ser, "M 3", 0.2)
    cmd(ser, "K 0", 0.2)
    cmd(ser, f"O 0 {c0_offset}", 0.2)
    cmd(ser, f"O 1 {c1_offset}", 0.2)
    cmd(ser, f"O 2 {c2_offset}", 0.2)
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
    data_dir = Path(__file__).parent / "data" / f"grid_3d_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    n = len(OFFSETS)
    n_total = n ** 3
    total_time = 2 * 30 + n_total * (STEP_DURATION + SETTLE_TIME)

    print()
    print("=" * 70)
    print("  3D OFFSET GRID v1 — ALL THREE COILS SWEPT")
    print(f"  Bench: {args.bench_note}")
    print(f"  Drive: single-tone {DRIVE_FREQ} Hz, TM 0, M=3, TD 100")
    print(f"  c0 offsets: {OFFSETS}")
    print(f"  c1 offsets: {OFFSETS}")
    print(f"  c2 offsets: {OFFSETS}")
    print(f"  Grid: {n} x {n} x {n} = {n_total} points")
    print(f"  Each point: {STEP_DURATION}s + {SETTLE_TIME}s settle")
    print(f"  Baselines: 30s drive-off before + after")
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
    print(f"\n  BASELINE PRE (drive off, 30s)...")
    stop_drive(ser)
    time.sleep(2.0)
    bl_pre_samples = collect_samples(ser, 30, "bl_pre")
    bl_pre = analyze(bl_pre_samples)
    for ci in range(3):
        print(f"    c{ci}: std={bl_pre[f'c{ci}_std']:.0f}, 16Hz={bl_pre[f'c{ci}_amp_16hz']:.1f}")

    # === 3D GRID ===
    print(f"\n  SWEEPING {n_total} grid points...")
    grid = []
    point_num = 0
    for c0_off in OFFSETS:
        for c1_off in OFFSETS:
            for c2_off in OFFSETS:
                point_num += 1
                print(f"\n  [{point_num}/{n_total}] c0@{c0_off} c1@{c1_off} c2@{c2_off}:")
                start_drive(ser, c0_off, c1_off, c2_off)
                time.sleep(3.0)
                samples = collect_samples(ser, STEP_DURATION, f"c0@{c0_off}_c1@{c1_off}_c2@{c2_off}")
                result = analyze(samples)
                result["c0_offset_deg"] = c0_off
                result["c1_offset_deg"] = c1_off
                result["c2_offset_deg"] = c2_off
                grid.append(result)

                for ci in range(3):
                    amp16 = result.get(f"c{ci}_amp_16hz", 0)
                    std = result.get(f"c{ci}_std", 0)
                    print(f"    c{ci}: std={std:.0f}, 16Hz={amp16:.1f}")

                stop_drive(ser)
                time.sleep(SETTLE_TIME)

    # === BASELINE POST ===
    print(f"\n  BASELINE POST (drive off, 30s)...")
    stop_drive(ser)
    time.sleep(2.0)
    bl_post_samples = collect_samples(ser, 30, "bl_post")
    bl_post = analyze(bl_post_samples)
    for ci in range(3):
        print(f"    c{ci}: std={bl_post[f'c{ci}_std']:.0f}, 16Hz={bl_post[f'c{ci}_amp_16hz']:.1f}")

    ser.close()

    # === SLICES: c1_std for each c0 offset ===
    print(f"\n{'='*70}")
    print("  3D GRID — c1_std SLICES (one c1×c2 heatmap per c0 offset)")
    print(f"{'='*70}")

    for c0_off in OFFSETS:
        print(f"\n  c0 @ {c0_off}:")
        header = f"  {'c1\\c2':>6}"
        for c2_off in OFFSETS:
            header += f"  {c2_off:>6}"
        print(header)
        print(f"  " + "-" * (8 + 8 * n))

        for c1_off in OFFSETS:
            row = f"  {c1_off:>6}"
            for c2_off in OFFSETS:
                pt = [g for g in grid
                      if g["c0_offset_deg"] == c0_off
                      and g["c1_offset_deg"] == c1_off
                      and g["c2_offset_deg"] == c2_off][0]
                row += f"  {pt['c1_std']:>6.0f}"
            print(row)

    # === SLICES: c0_amp_16hz for each c0 offset ===
    print(f"\n{'='*70}")
    print("  3D GRID — c0_amp_16hz SLICES")
    print(f"{'='*70}")

    for c0_off in OFFSETS:
        print(f"\n  c0 @ {c0_off}:")
        header = f"  {'c1\\c2':>6}"
        for c2_off in OFFSETS:
            header += f"  {c2_off:>6}"
        print(header)
        print(f"  " + "-" * (8 + 8 * n))

        for c1_off in OFFSETS:
            row = f"  {c1_off:>6}"
            for c2_off in OFFSETS:
                pt = [g for g in grid
                      if g["c0_offset_deg"] == c0_off
                      and g["c1_offset_deg"] == c1_off
                      and g["c2_offset_deg"] == c2_off][0]
                row += f"  {pt['c0_amp_16hz']:>6.1f}"
            print(row)

    # === SLICES: c2_std for each c0 offset ===
    print(f"\n{'='*70}")
    print("  3D GRID — c2_std SLICES (does c0 offset wake c2 up?)")
    print(f"{'='*70}")

    for c0_off in OFFSETS:
        print(f"\n  c0 @ {c0_off}:")
        header = f"  {'c1\\c2':>6}"
        for c2_off in OFFSETS:
            header += f"  {c2_off:>6}"
        print(header)
        print(f"  " + "-" * (8 + 8 * n))

        for c1_off in OFFSETS:
            row = f"  {c1_off:>6}"
            for c2_off in OFFSETS:
                pt = [g for g in grid
                      if g["c0_offset_deg"] == c0_off
                      and g["c1_offset_deg"] == c1_off
                      and g["c2_offset_deg"] == c2_off][0]
                row += f"  {pt['c2_std']:>6.0f}"
            print(row)

    # === KEY METRICS ===
    print(f"\n{'='*70}")
    print("  KEY METRICS")
    print(f"{'='*70}")

    for ci in range(3):
        stds = [g[f"c{ci}_std"] for g in grid]
        a16s = [g[f"c{ci}_amp_16hz"] for g in grid]

        min_i = np.argmin(stds)
        max_i = np.argmax(stds)
        min_pt = grid[min_i]
        max_pt = grid[max_i]

        bl_std = (bl_pre[f"c{ci}_std"] + bl_post[f"c{ci}_std"]) / 2

        print(f"\n  c{ci} (baseline std={bl_std:.0f}):")
        print(f"    std MIN: {min(stds):.0f} @ c0={min_pt['c0_offset_deg']}, c1={min_pt['c1_offset_deg']}, c2={min_pt['c2_offset_deg']}")
        print(f"    std MAX: {max(stds):.0f} @ c0={max_pt['c0_offset_deg']}, c1={max_pt['c1_offset_deg']}, c2={max_pt['c2_offset_deg']}")
        print(f"    ratio: {max(stds)/max(min(stds),1):.2f}x")
        print(f"    16Hz range: {min(a16s):.1f} — {max(a16s):.1f}")

    # === MARGINALS ===
    print(f"\n{'='*70}")
    print("  MARGINALS — mean c1_std for each coil's offset")
    print(f"{'='*70}")

    for coil_name, key in [("c0", "c0_offset_deg"), ("c1", "c1_offset_deg"), ("c2", "c2_offset_deg")]:
        print(f"\n  {coil_name} marginal:")
        for off in OFFSETS:
            pts = [g for g in grid if g[key] == off]
            mean_c1 = np.mean([p["c1_std"] for p in pts])
            mean_c0_16 = np.mean([p["c0_amp_16hz"] for p in pts])
            mean_c2 = np.mean([p["c2_std"] for p in pts])
            print(f"    {coil_name}@{off:>4}: c1_std={mean_c1:.0f}  c0_16Hz={mean_c0_16:.0f}  c2_std={mean_c2:.0f}")

    # === c0 OFFSET EFFECT ===
    print(f"\n{'='*70}")
    print("  c0 OFFSET EFFECT — does c0 offset change the game?")
    print(f"{'='*70}")

    for c0_off in OFFSETS:
        pts = [g for g in grid if g["c0_offset_deg"] == c0_off]
        c1_stds = [p["c1_std"] for p in pts]
        c0_16s = [p["c0_amp_16hz"] for p in pts]
        c2_stds = [p["c2_std"] for p in pts]
        print(f"\n  c0 @ {c0_off:>4}:  c1_std={np.mean(c1_stds):.0f} [{min(c1_stds):.0f}-{max(c1_stds):.0f}]  "
              f"c0_16Hz={np.mean(c0_16s):.0f} [{min(c0_16s):.0f}-{max(c0_16s):.0f}]  "
              f"c2_std={np.mean(c2_stds):.0f} [{min(c2_stds):.0f}-{max(c2_stds):.0f}]")

    print(f"\n{'='*70}")

    # === SAVE ===
    save = {
        "manifest": {
            "script": "grid_3d_v1.py", "version": "1.0", "timestamp": ts,
            "firmware": fw, "port": args.port,
            "bench_note": args.bench_note,
            "drive_freq_hz": DRIVE_FREQ, "drive_mode": "single-tone TM 0",
            "drive_params": "M=3, TD=100, K=0",
            "c0_offsets_deg": OFFSETS,
            "c1_offsets_deg": OFFSETS,
            "c2_offsets_deg": OFFSETS,
            "step_duration_s": STEP_DURATION, "settle_s": SETTLE_TIME,
            "lockin_freqs": LOCKIN_FREQS,
        },
        "baseline_pre": bl_pre,
        "baseline_post": bl_post,
        "grid": grid,
    }
    out = data_dir / "grid_3d_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)
    print(f"\n  Data: {data_dir}")
    print(f"{'='*70}")


if __name__ == "__main__":
    main()
