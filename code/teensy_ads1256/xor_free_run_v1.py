#!/usr/bin/env python3
"""xor_free_run_v1.py — LET THEM BE FREE.

XOR drive on, all offsets zero, continuous long observation.
No forcing, no reps, no stops. Watch what the coils choose.

Sliding-window lock-in: 5s windows every 2s over 300s (5 min).
Reports the natural engagement/disengagement rhythm, phase evolution,
and c1-c2 spread over time.

Usage:
  python xor_free_run_v1.py --port COM10 [--duration 300]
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

WINDOW_S = 5.0
STEP_S = 2.0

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


def configure_xor_drive(ser):
    for c, w in BASE_SEQ:
        cmd(ser, c, w)
    cmd(ser, "O 0 0", 0.2)
    cmd(ser, "O 1 0", 0.2)
    cmd(ser, "O 2 0", 0.2)
    cmd(ser, f"T {HI_FREQ}", 0.2)
    cmd(ser, f"L {LO_FREQ}", 0.8)
    deadline = time.time() + 2.0
    while time.time() < deadline:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"hdr"'):
                break
        time.sleep(0.01)


def lockin_window(samples, freq_hz, channel):
    if len(samples) < 100:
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


def main():
    ap = argparse.ArgumentParser(description="Free-run observation under XOR drive")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=300)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"xor_free_run_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    n_windows = int((args.duration - WINDOW_S) / STEP_S) + 1

    print()
    print("=" * 78)
    print("  XOR FREE RUN v1 — LET THEM BE FREE")
    print(f"  Drive: XOR two-tone L={LO_FREQ} Hz, T={HI_FREQ} Hz (TM 1)")
    print(f"  All offsets: 0 (no forcing)")
    print(f"  Lock-in at diff = {DIFF_FREQ} Hz")
    print(f"  Duration: {args.duration:.0f}s ({args.duration/60:.1f} min) continuous")
    print(f"  Analysis: {WINDOW_S}s windows every {STEP_S}s ({n_windows} windows)")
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
    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)
    ser.reset_input_buffer()
    noise_samples = []
    t0 = time.time()
    while time.time() - t0 < 5:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    noise_samples.append(json.loads(line))
                except (json.JSONDecodeError, KeyError):
                    pass
        else:
            time.sleep(0.0003)
    ser.write(b"g\n")
    time.sleep(0.05)
    ser.read(ser.in_waiting)

    noise = {}
    for ci in range(3):
        vals = np.array([s["ch"][ci] for s in noise_samples], dtype=np.float64)
        noise[f"c{ci}"] = {"std": round(float(np.std(vals)), 1)}
    print(f"    {len(noise_samples)} samples")
    for ci in range(3):
        print(f"    c{ci}: std={noise[f'c{ci}']['std']:.0f}")

    # Configure XOR drive — all offsets zero, let them be free
    print(f"\n  Starting XOR drive, all offsets 0. Watching for {args.duration:.0f}s...")
    configure_xor_drive(ser)
    time.sleep(2.0)

    # Continuous streaming
    all_samples = []
    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)
    ser.reset_input_buffer()

    stream_start = time.time()
    last_report = stream_start
    sample_count = 0

    while time.time() - stream_start < args.duration:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    s = json.loads(line)
                    s["_wall"] = time.time() - stream_start
                    all_samples.append(s)
                    sample_count += 1
                except (json.JSONDecodeError, KeyError):
                    pass
        else:
            time.sleep(0.0003)

        # Progress every 30s
        now = time.time()
        if now - last_report >= 30:
            elapsed = now - stream_start
            print(f"    {elapsed:.0f}s / {args.duration:.0f}s"
                  f"  ({sample_count} samples, {sample_count/elapsed:.0f} SPS)")
            last_report = now

    ser.write(b"g\n")
    time.sleep(0.05)
    ser.read(ser.in_waiting)
    ser.close()

    total_time = time.time() - stream_start
    print(f"\n  Collected {len(all_samples)} samples in {total_time:.1f}s"
          f" ({len(all_samples)/total_time:.0f} SPS)")

    # === SLIDING WINDOW ANALYSIS ===
    print(f"\n  Analyzing {n_windows} windows...")

    wall_times = np.array([s["_wall"] for s in all_samples])
    windows = []

    for wi in range(n_windows):
        t_start = wi * STEP_S
        t_end = t_start + WINDOW_S
        mask = (wall_times >= t_start) & (wall_times < t_end)
        win_samples = [all_samples[i] for i in range(len(all_samples)) if mask[i]]

        if len(win_samples) < 200:
            continue

        w = {"t": round(t_start + WINDOW_S / 2, 1), "n": len(win_samples)}
        for ci in range(3):
            amp, phi = lockin_window(win_samples, DIFF_FREQ, ci)
            w[f"c{ci}_amp"] = round(amp, 2)
            w[f"c{ci}_phi"] = round(phi, 2)

        amps = [w[f"c{ci}_amp"] for ci in range(3)]
        phis = [w[f"c{ci}_phi"] for ci in range(3)]
        w["all_in"] = all(a > 50 for a in amps)

        p1 = np.deg2rad(phis[1])
        p2 = np.deg2rad(phis[2])
        w["c1c2_spread"] = round(abs(np.degrees(
            np.arctan2(np.sin(p1 - p2), np.cos(p1 - p2)))), 1)

        p0 = np.deg2rad(phis[0])
        w["c0c1_spread"] = round(abs(np.degrees(
            np.arctan2(np.sin(p0 - p1), np.cos(p0 - p1)))), 1)

        windows.append(w)

    # === PRINT TIME SERIES ===
    print(f"\n" + "=" * 90)
    print("  FREE RUN TIME SERIES — WHAT THE COILS CHOSE")
    print("=" * 90)
    print(f"\n  {'t(s)':>6}  {'c0':>7}  {'c1':>7}  {'c2':>7}"
          f"  {'c1-c2':>6}  {'c0-c1':>6}  {'state':>12}"
          f"  {'phi0':>7}  {'phi1':>7}  {'phi2':>7}")
    print("  " + "-" * 86)

    engaged_windows = 0
    engagement_runs = []
    current_run = None

    for w in windows:
        amps = [w[f"c{ci}_amp"] for ci in range(3)]
        state = "ALL IN" if w["all_in"] else "2-in-1-out"
        if w["all_in"]:
            engaged_windows += 1
            if current_run is None:
                current_run = {"start": w["t"], "end": w["t"], "count": 1}
            else:
                current_run["end"] = w["t"]
                current_run["count"] += 1
        else:
            if current_run is not None:
                engagement_runs.append(current_run)
                current_run = None

        marker = " ***" if w["all_in"] else ""
        print(f"  {w['t']:6.1f}  {amps[0]:7.0f}  {amps[1]:7.0f}  {amps[2]:7.0f}"
              f"  {w['c1c2_spread']:5.1f}°  {w['c0c1_spread']:5.1f}°"
              f"  {state:>12}"
              f"  {w['c0_phi']:+7.1f}  {w['c1_phi']:+7.1f}  {w['c2_phi']:+7.1f}"
              f"{marker}")

    if current_run is not None:
        engagement_runs.append(current_run)

    # === STATISTICS ===
    total_windows = len(windows)
    pct = 100 * engaged_windows / total_windows if total_windows else 0

    print(f"\n" + "=" * 78)
    print("  SUMMARY")
    print("=" * 78)
    print(f"\n  Engagement: {engaged_windows}/{total_windows} windows"
          f" ({pct:.1f}%)")

    if engagement_runs:
        print(f"\n  Engagement runs (continuous ALL-IN stretches):")
        for i, run in enumerate(engagement_runs):
            dur = run["end"] - run["start"] + STEP_S
            print(f"    Run {i+1}: {run['start']:.0f}s - {run['end']:.0f}s"
                  f"  ({dur:.0f}s, {run['count']} windows)")

        durations = [r["end"] - r["start"] + STEP_S for r in engagement_runs]
        print(f"\n  Run stats: {len(engagement_runs)} runs,"
              f" mean {np.mean(durations):.1f}s,"
              f" max {np.max(durations):.1f}s,"
              f" min {np.min(durations):.1f}s")

    # Phase analysis when engaged
    engaged_spreads = [w["c1c2_spread"] for w in windows if w["all_in"]]
    engaged_c0c1 = [w["c0c1_spread"] for w in windows if w["all_in"]]
    if engaged_spreads:
        print(f"\n  When engaged (ALL IN):")
        print(f"    c1-c2 spread: mean={np.mean(engaged_spreads):.1f}°,"
              f" std={np.std(engaged_spreads):.1f}°,"
              f" median={np.median(engaged_spreads):.1f}°")
        print(f"    c0-c1 spread: mean={np.mean(engaged_c0c1):.1f}°,"
              f" std={np.std(engaged_c0c1):.1f}°")

        # Amplitude stats when engaged
        for ci in range(3):
            ea = [w[f"c{ci}_amp"] for w in windows if w["all_in"]]
            print(f"    c{ci} amp: mean={np.mean(ea):.0f},"
                  f" std={np.std(ea):.0f},"
                  f" min={np.min(ea):.0f}, max={np.max(ea):.0f}")

    # Phase analysis when NOT engaged
    dis_spreads = [w["c1c2_spread"] for w in windows if not w["all_in"]]
    if dis_spreads:
        print(f"\n  When disengaged (2-in-1-out):")
        print(f"    c1-c2 spread: mean={np.mean(dis_spreads):.1f}°,"
              f" std={np.std(dis_spreads):.1f}°")
        for ci in range(3):
            da = [w[f"c{ci}_amp"] for w in windows if not w["all_in"]]
            print(f"    c{ci} amp: mean={np.mean(da):.0f},"
                  f" std={np.std(da):.0f}")

    # Phase drift tracking
    if len(windows) > 10:
        print(f"\n  Phase evolution (first 10 → last 10 engaged windows):")
        eng_wins = [w for w in windows if w["all_in"]]
        if len(eng_wins) >= 20:
            for ci in range(3):
                first = np.mean([w[f"c{ci}_phi"] for w in eng_wins[:10]])
                last = np.mean([w[f"c{ci}_phi"] for w in eng_wins[-10:]])
                print(f"    c{ci}: {first:+.1f}° → {last:+.1f}°"
                      f"  (drift: {last-first:+.1f}°)")

    # Save
    save = {
        "manifest": {
            "script": "xor_free_run_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "lo_freq_hz": LO_FREQ,
            "hi_freq_hz": HI_FREQ,
            "diff_freq_hz": DIFF_FREQ,
            "drive_mode": "XOR two-tone TM 1, TD 100, M 3, K 0, all offsets 0",
            "duration_s": args.duration,
            "actual_duration_s": round(total_time, 1),
            "window_s": WINDOW_S,
            "step_s": STEP_S,
            "n_samples": len(all_samples),
            "n_windows": len(windows),
            "note": "Free-run observation. XOR drive, no forcing. "
                    "Watch the natural engagement rhythm.",
        },
        "noise_baseline": noise,
        "windows": windows,
        "engagement_runs": engagement_runs,
        "stats": {
            "engaged_windows": engaged_windows,
            "total_windows": total_windows,
            "engagement_pct": round(pct, 1),
            "n_runs": len(engagement_runs),
        },
    }

    out = data_dir / "xor_free_run_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 78)


if __name__ == "__main__":
    main()
