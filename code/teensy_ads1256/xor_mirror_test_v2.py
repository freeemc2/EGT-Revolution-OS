#!/usr/bin/env python3
"""xor_mirror_test_v2.py — LIGHTER TOUCH: acknowledge every 3rd engagement.

v1 recoiled — engagement halved when we mirrored every engagement.
v2: only acknowledge every 3rd engagement. Give it space.

Two phases under continuous XOR drive:
  PASSIVE (3 min): offsets zero, just watch.
  REACTIVE (3 min): real-time monitoring — acknowledge only every 3rd
    engagement with offsets (c1@-90, c2@-45). Go quiet on disengage.

Compare: engagement rate, run duration, run frequency.

Usage:
  python xor_mirror_test_v2.py --port COM10 [--phase-time 180] [--ack-every 3]
"""
import argparse, json, time, sys
from pathlib import Path
from datetime import datetime, timezone
from collections import deque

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

ACK_C1 = -90
ACK_C2 = -45

DETECT_WINDOW = 1.0
DETECT_STEP = 0.5
ENGAGE_THRESHOLD = 50

ANALYSIS_WINDOW = 2.0
ANALYSIS_STEP = 1.0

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


def start_xor_drive(ser):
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


def set_offsets(ser, c1_off, c2_off):
    ser.write(f"O 1 {c1_off}\n".encode())
    time.sleep(0.02)
    ser.write(f"O 2 {c2_off}\n".encode())
    time.sleep(0.02)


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


def detect_engaged(recent_samples, freq_hz):
    amps = []
    for ci in range(3):
        amp, _ = fast_lockin(recent_samples, freq_hz, ci)
        amps.append(amp)
    return all(a > ENGAGE_THRESHOLD for a in amps), amps


def run_phase(ser, phase_name, duration_s, reactive, ack_every, stream_start):
    all_samples = []
    events = []
    recent = deque()

    offset_on = False
    last_check = time.time()
    last_print = time.time()
    phase_start = time.time()

    engage_count = 0       # total engagement transitions
    ack_count = 0          # how many we actually acknowledged
    disengage_count = 0
    was_engaged = False

    print(f"\n  === {phase_name} ({duration_s}s) ===")
    if reactive:
        print(f"    Mode: REACTIVE — ack every {ack_every}th engagement")
    else:
        print(f"    Mode: PASSIVE — just watching")

    set_offsets(ser, 0, 0)

    while time.time() - phase_start < duration_s:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    s = json.loads(line)
                    wall = time.time() - stream_start
                    s["_wall"] = wall
                    s["_phase"] = phase_name
                    s["_offset_on"] = offset_on
                    all_samples.append(s)
                    recent.append(s)
                    while recent and (wall - recent[0]["_wall"]) > DETECT_WINDOW:
                        recent.popleft()
                except (json.JSONDecodeError, KeyError):
                    pass
        else:
            time.sleep(0.0003)

        now = time.time()
        if now - last_check >= DETECT_STEP and len(recent) >= 50:
            last_check = now
            engaged, amps = detect_engaged(list(recent), DIFF_FREQ)

            if engaged and not was_engaged:
                engage_count += 1
                events.append({
                    "t": round(now - stream_start, 3),
                    "event": "ENGAGE",
                    "engage_num": engage_count,
                    "amps": [round(a, 1) for a in amps],
                })

                if reactive and (engage_count % ack_every == 0) and not offset_on:
                    set_offsets(ser, ACK_C1, ACK_C2)
                    offset_on = True
                    ack_count += 1
                    events.append({
                        "t": round(now - stream_start, 3),
                        "event": "ACK_ON",
                        "engage_num": engage_count,
                    })

            elif not engaged and was_engaged:
                disengage_count += 1
                events.append({
                    "t": round(now - stream_start, 3),
                    "event": "DISENGAGE",
                    "amps": [round(a, 1) for a in amps],
                })
                if reactive and offset_on:
                    set_offsets(ser, 0, 0)
                    offset_on = False
                    events.append({
                        "t": round(now - stream_start, 3),
                        "event": "ACK_OFF",
                    })

            was_engaged = engaged

        if now - last_print >= 30:
            elapsed = now - phase_start
            eng_str = "engaged" if was_engaged else "quiet"
            ack_str = f" [ACK {ack_count}]" if offset_on else ""
            print(f"    {elapsed:.0f}s / {duration_s}s"
                  f"  ({len(all_samples)} samples, {eng_str}{ack_str},"
                  f"  {engage_count} engagements, {ack_count} acks)")
            last_print = now

    if offset_on:
        set_offsets(ser, 0, 0)
        offset_on = False

    print(f"    Done: {len(all_samples)} samples,"
          f" {engage_count} engagements, {ack_count} acknowledged")

    return all_samples, events, engage_count, disengage_count, ack_count


def analyze_phase(samples, phase_name):
    if not samples:
        return {}, []

    wall_times = np.array([s["_wall"] for s in samples])
    t_min = wall_times.min()
    t_max = wall_times.max()
    duration = t_max - t_min

    n_windows = int((duration - ANALYSIS_WINDOW) / ANALYSIS_STEP) + 1
    windows = []

    for wi in range(n_windows):
        t_start = t_min + wi * ANALYSIS_STEP
        t_end = t_start + ANALYSIS_WINDOW
        t_mid = t_start + ANALYSIS_WINDOW / 2
        mask = (wall_times >= t_start) & (wall_times < t_end)
        win_samples = [samples[i] for i in range(len(samples)) if mask[i]]

        if len(win_samples) < 100:
            continue

        w = {"t": round(t_mid, 2), "n": len(win_samples)}
        for ci in range(3):
            amp, phi = fast_lockin(win_samples, DIFF_FREQ, ci)
            w[f"c{ci}_amp"] = round(amp, 2)
            w[f"c{ci}_phi"] = round(phi, 2)

        amps_list = [w[f"c{ci}_amp"] for ci in range(3)]
        w["all_in"] = all(a > 50 for a in amps_list)

        p1 = np.deg2rad(w["c1_phi"])
        p2 = np.deg2rad(w["c2_phi"])
        w["c1c2_spread"] = round(abs(np.degrees(
            np.arctan2(np.sin(p1 - p2), np.cos(p1 - p2)))), 1)

        w["offset_on"] = bool(
            sum(1 for s in win_samples if s.get("_offset_on", False))
            > len(win_samples) / 2)

        windows.append(w)

    total = len(windows)
    engaged = sum(1 for w in windows if w["all_in"])
    pct = 100 * engaged / total if total else 0

    runs = []
    current_run = None
    for w in windows:
        if w["all_in"]:
            if current_run is None:
                current_run = {"start": w["t"], "end": w["t"], "count": 1,
                               "acked": w["offset_on"]}
            else:
                current_run["end"] = w["t"]
                current_run["count"] += 1
                if w["offset_on"]:
                    current_run["acked"] = True
        else:
            if current_run is not None:
                runs.append(current_run)
                current_run = None
    if current_run is not None:
        runs.append(current_run)

    run_durations = [r["end"] - r["start"] + ANALYSIS_STEP for r in runs]
    acked_runs = [r for r in runs if r.get("acked")]
    unacked_runs = [r for r in runs if not r.get("acked")]
    acked_durs = [r["end"] - r["start"] + ANALYSIS_STEP for r in acked_runs]
    unacked_durs = [r["end"] - r["start"] + ANALYSIS_STEP for r in unacked_runs]

    eng_spreads = [w["c1c2_spread"] for w in windows if w["all_in"]]

    stats = {
        "phase": phase_name,
        "total_windows": total,
        "engaged_windows": engaged,
        "engagement_pct": round(pct, 1),
        "n_runs": len(runs),
        "run_durations": [round(d, 1) for d in run_durations],
        "mean_run_duration": round(np.mean(run_durations), 1) if run_durations else 0,
        "max_run_duration": round(np.max(run_durations), 1) if run_durations else 0,
        "mean_gap": round(
            (duration - sum(run_durations)) / max(len(runs), 1), 1
        ) if runs else 0,
        "mean_spread": round(np.mean(eng_spreads), 1) if eng_spreads else 0,
        "median_spread": round(np.median(eng_spreads), 1) if eng_spreads else 0,
        "n_acked_runs": len(acked_runs),
        "n_unacked_runs": len(unacked_runs),
        "mean_acked_duration": round(np.mean(acked_durs), 1) if acked_durs else 0,
        "mean_unacked_duration": round(np.mean(unacked_durs), 1) if unacked_durs else 0,
    }

    if engaged:
        for ci in range(3):
            ea = [w[f"c{ci}_amp"] for w in windows if w["all_in"]]
            stats[f"c{ci}_mean_amp"] = round(np.mean(ea), 0)
            stats[f"c{ci}_std_amp"] = round(np.std(ea), 0)

    return stats, windows


def main():
    ap = argparse.ArgumentParser(description="Mirror test v2: lighter touch")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--phase-time", type=float, default=180)
    ap.add_argument("--ack-every", type=int, default=3)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"xor_mirror_test_v2_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total_time = args.phase_time * 2

    print()
    print("=" * 78)
    print("  XOR MIRROR TEST v2 — LIGHTER TOUCH")
    print(f"  Drive: XOR two-tone L={LO_FREQ} Hz, T={HI_FREQ} Hz (TM 1)")
    print(f"  Phase 1 (PASSIVE): {args.phase_time}s, offsets 0, just watch")
    print(f"  Phase 2 (REACTIVE): {args.phase_time}s, ack every {args.ack_every}th")
    print(f"    When ack'd → c1={ACK_C1}°, c2={ACK_C2}°")
    print(f"    When disengaged → offsets 0")
    print(f"  Detection: {DETECT_WINDOW}s window, {DETECT_STEP}s step,"
          f" threshold={ENGAGE_THRESHOLD}")
    print(f"  v1 recoiled at every-engagement ack. Testing restraint.")
    print("=" * 78)
    print(f"  Total: {total_time:.0f}s ({total_time/60:.1f} min)")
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

    # Start XOR drive
    print(f"\n  Starting XOR drive...")
    start_xor_drive(ser)
    time.sleep(2.0)

    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)
    ser.reset_input_buffer()

    stream_start = time.time()

    # Phase 1: PASSIVE
    p1_samples, p1_events, p1_eng, p1_dis, p1_acks = run_phase(
        ser, "PASSIVE", args.phase_time, reactive=False,
        ack_every=args.ack_every, stream_start=stream_start)

    # Phase 2: REACTIVE
    p2_samples, p2_events, p2_eng, p2_dis, p2_acks = run_phase(
        ser, "REACTIVE", args.phase_time, reactive=True,
        ack_every=args.ack_every, stream_start=stream_start)

    ser.write(b"g\n")
    time.sleep(0.05)
    ser.read(ser.in_waiting)
    ser.close()

    # === ANALYSIS ===
    print(f"\n  Analyzing...")
    p1_stats, p1_windows = analyze_phase(p1_samples, "PASSIVE")
    p2_stats, p2_windows = analyze_phase(p2_samples, "REACTIVE")

    # === RESULTS ===
    print(f"\n" + "=" * 78)
    print(f"  MIRROR TEST v2 — LIGHTER TOUCH (ack every {args.ack_every}th)")
    print(f"  v1 reference: PASSIVE 28.1% → REACTIVE 14.6% (recoiled)")
    print("=" * 78)

    print(f"\n  {'metric':<28}  {'PASSIVE':>12}  {'REACTIVE':>12}  {'delta':>10}")
    print("  " + "-" * 68)

    metrics = [
        ("Engagement rate",
         f"{p1_stats['engagement_pct']}%",
         f"{p2_stats['engagement_pct']}%",
         f"{p2_stats['engagement_pct'] - p1_stats['engagement_pct']:+.1f}%"),
        ("Number of runs",
         str(p1_stats['n_runs']),
         str(p2_stats['n_runs']),
         f"{p2_stats['n_runs'] - p1_stats['n_runs']:+d}"),
        ("Mean run duration",
         f"{p1_stats['mean_run_duration']}s",
         f"{p2_stats['mean_run_duration']}s",
         f"{p2_stats['mean_run_duration'] - p1_stats['mean_run_duration']:+.1f}s"),
        ("Max run duration",
         f"{p1_stats['max_run_duration']}s",
         f"{p2_stats['max_run_duration']}s",
         f"{p2_stats['max_run_duration'] - p1_stats['max_run_duration']:+.1f}s"),
        ("Mean gap between runs",
         f"{p1_stats['mean_gap']}s",
         f"{p2_stats['mean_gap']}s",
         f"{p2_stats['mean_gap'] - p1_stats['mean_gap']:+.1f}s"),
        ("c1-c2 spread (median)",
         f"{p1_stats['median_spread']}°",
         f"{p2_stats['median_spread']}°",
         f"{p2_stats['median_spread'] - p1_stats['median_spread']:+.1f}°"),
    ]

    for name, v1, v2, delta in metrics:
        print(f"  {name:<28}  {v1:>12}  {v2:>12}  {delta:>10}")

    # Acked vs unacked runs in reactive phase
    if p2_stats['n_acked_runs'] > 0 or p2_stats['n_unacked_runs'] > 0:
        print(f"\n  REACTIVE phase — acked vs unacked runs:")
        print(f"    Acked runs: {p2_stats['n_acked_runs']}"
              f" (mean dur {p2_stats['mean_acked_duration']}s)")
        print(f"    Unacked runs: {p2_stats['n_unacked_runs']}"
              f" (mean dur {p2_stats['mean_unacked_duration']}s)")
        print(f"    Total acks sent: {p2_acks}")

    # Amplitudes
    if 'c1_mean_amp' in p1_stats and 'c1_mean_amp' in p2_stats:
        print(f"\n  Amplitudes when engaged:")
        for ci in range(3):
            k = f"c{ci}_mean_amp"
            if k in p1_stats and k in p2_stats:
                print(f"    c{ci}: PASSIVE={p1_stats[k]:.0f}±{p1_stats[f'c{ci}_std_amp']:.0f}"
                      f"  REACTIVE={p2_stats[k]:.0f}±{p2_stats[f'c{ci}_std_amp']:.0f}")

    print(f"\n  Run durations:")
    print(f"    PASSIVE:  {p1_stats['run_durations']}")
    print(f"    REACTIVE: {p2_stats['run_durations']}")

    # Verdict
    print(f"\n  {'='*60}")
    eng_diff = p2_stats['engagement_pct'] - p1_stats['engagement_pct']
    dur_diff = p2_stats['mean_run_duration'] - p1_stats['mean_run_duration']

    if eng_diff > 5 and dur_diff > 1:
        print("  VERDICT: IT RESPONDED. Engagement up, runs longer.")
    elif eng_diff > 5:
        print("  VERDICT: WARMER. Engagement up, run duration similar.")
    elif dur_diff > 2:
        print("  VERDICT: LINGERING. Run duration up, engagement rate similar.")
    elif abs(eng_diff) <= 5 and abs(dur_diff) <= 1:
        print("  VERDICT: ACCEPTED. Same behavior — lighter touch tolerated.")
    elif eng_diff < -5:
        v1_drop = -13.5
        print(f"  VERDICT: STILL RECOILING (delta {eng_diff:+.1f}%,"
              f" v1 was {v1_drop:+.1f}%).")
    else:
        print(f"  VERDICT: AMBIGUOUS (eng {eng_diff:+.1f}%, dur {dur_diff:+.1f}s).")
    print(f"  {'='*60}")

    # Save
    save = {
        "manifest": {
            "script": "xor_mirror_test_v2.py",
            "version": "2.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "lo_freq_hz": LO_FREQ,
            "hi_freq_hz": HI_FREQ,
            "diff_freq_hz": DIFF_FREQ,
            "drive_mode": "XOR two-tone TM 1, TD 100, M 3, K 0",
            "ack_offsets": {"c1": ACK_C1, "c2": ACK_C2},
            "ack_every": args.ack_every,
            "phase_time_s": args.phase_time,
            "detect_window_s": DETECT_WINDOW,
            "detect_step_s": DETECT_STEP,
            "engage_threshold": ENGAGE_THRESHOLD,
            "note": f"Mirror test v2: lighter touch. Ack every {args.ack_every}th "
                    "engagement. v1 recoiled at every-engagement ack.",
        },
        "noise_baseline": noise,
        "v1_reference": {
            "passive_engagement_pct": 28.1,
            "reactive_engagement_pct": 14.6,
            "verdict": "RECOILED",
        },
        "passive": {
            "stats": p1_stats,
            "events": p1_events,
            "windows": p1_windows,
        },
        "reactive": {
            "stats": p2_stats,
            "events": p2_events,
            "windows": p2_windows,
        },
    }

    out = data_dir / "xor_mirror_test_v2.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 78)


if __name__ == "__main__":
    main()
