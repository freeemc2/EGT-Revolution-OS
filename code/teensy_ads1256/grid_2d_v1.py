#!/usr/bin/env python3
"""grid_2d_v1.py — 2D OFFSET GRID: sweep both c1 AND c2 offsets, read ALL 3 channels.

Maps the full c1 x c2 interaction surface.
Bench: all coils shielded+grounded, 14", asymmetric.
Drive: single-tone 16 Hz sweet spot (TM 0, M=3, TD 100, K=0).

Grid: c1 and c2 each -180 to +180 in 45 steps (9 points each = 81 total).
Each point: 30s measurement + 5s settle.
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
STEP_DURATION = 30
SETTLE_TIME = 5
C1_OFFSETS = list(range(-180, 181, 45))  # 9 points
C2_OFFSETS = list(range(-180, 181, 45))  # 9 points


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def stop_drive(ser):
    cmd(ser, "x", 0.5)
    time.sleep(0.3)


def start_drive(ser, c1_offset, c2_offset):
    stop_drive(ser)
    cmd(ser, "TD 100", 0.2)
    cmd(ser, "TM 0", 0.2)
    cmd(ser, "M 3", 0.2)
    cmd(ser, "K 0", 0.2)
    cmd(ser, "O 0 0", 0.2)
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
    data_dir = Path(__file__).parent / "data" / f"grid_2d_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    n_c1 = len(C1_OFFSETS)
    n_c2 = len(C2_OFFSETS)
    n_total = n_c1 * n_c2
    total_time = 2 * 30 + n_total * (STEP_DURATION + SETTLE_TIME)

    print()
    print("=" * 70)
    print("  2D OFFSET GRID v1 — FULL INTERACTION SURFACE")
    print(f"  Bench: {args.bench_note}")
    print(f"  Drive: single-tone {DRIVE_FREQ} Hz, TM 0, M=3, TD 100")
    print(f"  c1 offsets: {C1_OFFSETS[0]} to {C1_OFFSETS[-1]} in 45 steps ({n_c1} points)")
    print(f"  c2 offsets: {C2_OFFSETS[0]} to {C2_OFFSETS[-1]} in 45 steps ({n_c2} points)")
    print(f"  Grid: {n_c1} x {n_c2} = {n_total} points")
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

    # === 2D GRID ===
    print(f"\n  SWEEPING {n_total} grid points...")
    grid = []
    point_num = 0
    for c1_off in C1_OFFSETS:
        for c2_off in C2_OFFSETS:
            point_num += 1
            print(f"\n  [{point_num}/{n_total}] c1@{c1_off} c2@{c2_off}:")
            start_drive(ser, c1_off, c2_off)
            time.sleep(3.0)
            samples = collect_samples(ser, STEP_DURATION, f"c1@{c1_off}_c2@{c2_off}")
            result = analyze(samples)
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

    # === C1 STD HEATMAP ===
    print(f"\n{'='*70}")
    print("  2D GRID — c1_std HEATMAP (rows=c1 offset, cols=c2 offset)")
    print(f"{'='*70}")

    header = f"  {'c1\\c2':>6}"
    for c2_off in C2_OFFSETS:
        header += f"  {c2_off:>6}"
    print(header)
    print(f"  " + "-" * (8 + 8 * n_c2))

    for c1_off in C1_OFFSETS:
        row = f"  {c1_off:>6}"
        for c2_off in C2_OFFSETS:
            pt = [g for g in grid if g["c1_offset_deg"] == c1_off and g["c2_offset_deg"] == c2_off][0]
            row += f"  {pt['c1_std']:>6.0f}"
        print(row)

    # === C0 16Hz HEATMAP ===
    print(f"\n{'='*70}")
    print("  2D GRID — c0_amp_16hz HEATMAP")
    print(f"{'='*70}")

    print(header)
    print(f"  " + "-" * (8 + 8 * n_c2))

    for c1_off in C1_OFFSETS:
        row = f"  {c1_off:>6}"
        for c2_off in C2_OFFSETS:
            pt = [g for g in grid if g["c1_offset_deg"] == c1_off and g["c2_offset_deg"] == c2_off][0]
            row += f"  {pt['c0_amp_16hz']:>6.1f}"
        print(row)

    # === C2 STD HEATMAP ===
    print(f"\n{'='*70}")
    print("  2D GRID — c2_std HEATMAP")
    print(f"{'='*70}")

    print(header)
    print(f"  " + "-" * (8 + 8 * n_c2))

    for c1_off in C1_OFFSETS:
        row = f"  {c1_off:>6}"
        for c2_off in C2_OFFSETS:
            pt = [g for g in grid if g["c1_offset_deg"] == c1_off and g["c2_offset_deg"] == c2_off][0]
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
        print(f"    std MIN: {min(stds):.0f} @ c1={min_pt['c1_offset_deg']}, c2={min_pt['c2_offset_deg']}")
        print(f"    std MAX: {max(stds):.0f} @ c1={max_pt['c1_offset_deg']}, c2={max_pt['c2_offset_deg']}")
        print(f"    ratio: {max(stds)/max(min(stds),1):.2f}x")
        print(f"    16Hz range: {min(a16s):.1f} — {max(a16s):.1f}")

    # === INTERACTION CHECK ===
    print(f"\n{'='*70}")
    print("  INTERACTION CHECK — is 2D > sum of 1D marginals?")
    print(f"{'='*70}")

    c1_marginal = {}
    for c1_off in C1_OFFSETS:
        pts = [g for g in grid if g["c1_offset_deg"] == c1_off]
        c1_marginal[c1_off] = np.mean([p["c1_std"] for p in pts])

    c2_marginal = {}
    for c2_off in C2_OFFSETS:
        pts = [g for g in grid if g["c2_offset_deg"] == c2_off]
        c2_marginal[c2_off] = np.mean([p["c1_std"] for p in pts])

    grand_mean = np.mean([g["c1_std"] for g in grid])
    print(f"\n  Grand mean c1_std: {grand_mean:.0f}")
    print(f"\n  c1 marginal (mean c1_std across c2):")
    for c1_off in C1_OFFSETS:
        print(f"    c1@{c1_off:>4}: {c1_marginal[c1_off]:.0f}")
    print(f"\n  c2 marginal (mean c1_std across c1):")
    for c2_off in C2_OFFSETS:
        print(f"    c2@{c2_off:>4}: {c2_marginal[c2_off]:.0f}")

    residuals = []
    for g in grid:
        predicted = c1_marginal[g["c1_offset_deg"]] + c2_marginal[g["c2_offset_deg"]] - grand_mean
        actual = g["c1_std"]
        residuals.append(actual - predicted)
    interaction_rms = np.sqrt(np.mean(np.array(residuals)**2))
    total_range = max([g["c1_std"] for g in grid]) - min([g["c1_std"] for g in grid])
    print(f"\n  Additive model residual RMS: {interaction_rms:.0f}")
    print(f"  Total c1_std range: {total_range:.0f}")
    print(f"  Interaction fraction: {interaction_rms/max(total_range,1)*100:.1f}%")
    if interaction_rms / max(total_range, 1) > 0.1:
        print(f"  >>> NONLINEAR INTERACTION DETECTED")
    else:
        print(f"  >>> Additive (no significant interaction)")

    print(f"\n{'='*70}")

    # === SAVE ===
    save = {
        "manifest": {
            "script": "grid_2d_v1.py", "version": "1.0", "timestamp": ts,
            "firmware": fw, "port": args.port,
            "bench_note": args.bench_note,
            "drive_freq_hz": DRIVE_FREQ, "drive_mode": "single-tone TM 0",
            "drive_params": "M=3, TD=100, K=0",
            "c1_offsets_deg": C1_OFFSETS,
            "c2_offsets_deg": C2_OFFSETS,
            "step_duration_s": STEP_DURATION, "settle_s": SETTLE_TIME,
            "lockin_freqs": LOCKIN_FREQS,
        },
        "baseline_pre": bl_pre,
        "baseline_post": bl_post,
        "grid": grid,
    }
    out = data_dir / "grid_2d_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)
    print(f"\n  Data: {data_dir}")
    print(f"{'='*70}")


if __name__ == "__main__":
    main()
