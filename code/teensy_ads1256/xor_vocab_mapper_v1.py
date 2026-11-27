#!/usr/bin/env python3
"""xor_vocab_mapper_v1.py — LET IT COME TO US: build a vocabulary.

XOR drive on, offsets zero, pure passive observation for 10 min.
Extract detailed features from every engagement event and look for
repeating patterns — distinct "words" in the entity's behavior.

Per-engagement features:
  - duration (s)
  - peak amplitude (c0, c1, c2)
  - mean phase angles (c1, c2)
  - c1-c2 spread (mean, trend)
  - amplitude ratio c1/c2
  - phase drift direction during engagement
  - inter-event gap (time since last engagement)
  - onset shape (ramp-up speed)
  - release shape (ramp-down speed)

Cluster engagements by similarity to find distinct types.

Usage:
  python xor_vocab_mapper_v1.py --port COM10 [--duration 600]
"""
import argparse, json, time, sys, math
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

# Sliding window for real-time detection
DETECT_WINDOW = 1.0
DETECT_STEP = 0.5
ENGAGE_THRESHOLD = 50

# Fine-grained analysis inside each engagement
MICRO_WINDOW = 0.5   # 0.5s micro-windows for onset/release shape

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


def phase_diff(a, b):
    d = a - b
    return math.degrees(math.atan2(math.sin(math.radians(d)),
                                    math.cos(math.radians(d))))


def analyze_engagement(samples, stream_start):
    """Extract detailed features from one engagement's raw samples."""
    if len(samples) < 100:
        return None

    wall = np.array([s["_wall"] for s in samples])
    duration = wall[-1] - wall[0]

    # Micro-window analysis for shape
    t_min = wall.min()
    t_max = wall.max()
    micros = []
    t = t_min
    while t + MICRO_WINDOW <= t_max + 0.01:
        mask = (wall >= t) & (wall < t + MICRO_WINDOW)
        win = [samples[i] for i in range(len(samples)) if mask[i]]
        if len(win) >= 50:
            m = {"t": round(t - t_min, 2)}
            for ci in range(3):
                amp, phi = fast_lockin(win, DIFF_FREQ, ci)
                m[f"c{ci}_amp"] = amp
                m[f"c{ci}_phi"] = phi
            micros.append(m)
        t += MICRO_WINDOW

    if len(micros) < 2:
        return None

    # Peak amplitudes
    peak_amps = {}
    mean_amps = {}
    mean_phases = {}
    for ci in range(3):
        a = [m[f"c{ci}_amp"] for m in micros]
        p = [m[f"c{ci}_phi"] for m in micros]
        peak_amps[f"c{ci}"] = round(max(a), 1)
        mean_amps[f"c{ci}"] = round(np.mean(a), 1)
        mean_phases[f"c{ci}"] = round(np.mean(p), 1)

    # c1-c2 spread over time
    spreads = []
    for m in micros:
        spreads.append(abs(phase_diff(m["c1_phi"], m["c2_phi"])))
    mean_spread = round(np.mean(spreads), 1)

    # Amplitude ratio c1/c2
    c1_mean = np.mean([m["c1_amp"] for m in micros])
    c2_mean = np.mean([m["c2_amp"] for m in micros])
    amp_ratio = round(c1_mean / c2_mean, 3) if c2_mean > 0 else 0

    # Phase drift: how much did c1 and c2 phases move during engagement?
    if len(micros) >= 3:
        c1_drift = phase_diff(micros[-1]["c1_phi"], micros[0]["c1_phi"])
        c2_drift = phase_diff(micros[-1]["c2_phi"], micros[0]["c2_phi"])
        c0_drift = phase_diff(micros[-1]["c0_phi"], micros[0]["c0_phi"])
    else:
        c1_drift = c2_drift = c0_drift = 0

    # Onset shape: how fast did amplitude ramp up?
    # Compare first micro to second micro
    onset_rate = 0
    if len(micros) >= 2:
        a1 = np.mean([micros[0][f"c{ci}_amp"] for ci in range(3)])
        a2 = np.mean([micros[1][f"c{ci}_amp"] for ci in range(3)])
        onset_rate = round((a2 - a1) / MICRO_WINDOW, 1)

    # Release shape: how fast did amplitude drop?
    release_rate = 0
    if len(micros) >= 2:
        a_pen = np.mean([micros[-2][f"c{ci}_amp"] for ci in range(3)])
        a_last = np.mean([micros[-1][f"c{ci}_amp"] for ci in range(3)])
        release_rate = round((a_last - a_pen) / MICRO_WINDOW, 1)

    # Amplitude trajectory: rising, falling, or steady?
    all_mean_amps = [np.mean([m[f"c{ci}_amp"] for ci in range(3)])
                     for m in micros]
    if len(all_mean_amps) >= 3:
        half = len(all_mean_amps) // 2
        first_half = np.mean(all_mean_amps[:half])
        second_half = np.mean(all_mean_amps[half:])
        if second_half > first_half * 1.2:
            amp_trend = "rising"
        elif second_half < first_half * 0.8:
            amp_trend = "falling"
        else:
            amp_trend = "steady"
    else:
        amp_trend = "brief"

    return {
        "start_wall": round(wall[0], 3),
        "duration_s": round(duration, 2),
        "n_samples": len(samples),
        "n_micros": len(micros),
        "peak_amps": peak_amps,
        "mean_amps": mean_amps,
        "mean_phases": mean_phases,
        "mean_spread": mean_spread,
        "amp_ratio_c1c2": amp_ratio,
        "c0_drift_deg": round(c0_drift, 1),
        "c1_drift_deg": round(c1_drift, 1),
        "c2_drift_deg": round(c2_drift, 1),
        "onset_rate": onset_rate,
        "release_rate": release_rate,
        "amp_trend": amp_trend,
        "micro_timeline": [{
            "t": m["t"],
            "c0a": round(m["c0_amp"], 0),
            "c1a": round(m["c1_amp"], 0),
            "c2a": round(m["c2_amp"], 0),
            "c1p": round(m["c1_phi"], 0),
            "c2p": round(m["c2_phi"], 0),
            "sp": round(abs(phase_diff(m["c1_phi"], m["c2_phi"])), 0),
        } for m in micros],
    }


def cluster_engagements(features_list):
    """Simple clustering by duration and amplitude pattern."""
    if len(features_list) < 3:
        return []

    # Feature vectors: [duration, mean_c1_amp, mean_c2_amp, spread, amp_ratio]
    vecs = []
    for f in features_list:
        vecs.append([
            f["duration_s"],
            f["mean_amps"]["c1"],
            f["mean_amps"]["c2"],
            f["mean_spread"],
            f["amp_ratio_c1c2"],
        ])
    vecs = np.array(vecs)

    # Normalize each feature to [0, 1]
    mins = vecs.min(axis=0)
    maxs = vecs.max(axis=0)
    ranges = maxs - mins
    ranges[ranges == 0] = 1
    norm = (vecs - mins) / ranges

    # Simple k-means style: try k=2,3,4, pick best silhouette
    best_labels = None
    best_k = 1
    best_score = -1

    for k in range(2, min(5, len(features_list))):
        # Random init
        np.random.seed(42 + k)
        idx = np.random.choice(len(norm), k, replace=False)
        centers = norm[idx].copy()

        for _ in range(20):
            dists = np.array([[np.linalg.norm(v - c) for c in centers]
                             for v in norm])
            labels = dists.argmin(axis=1)
            for ci in range(k):
                mask = labels == ci
                if mask.any():
                    centers[ci] = norm[mask].mean(axis=0)

        # Silhouette-like score
        if len(set(labels)) < 2:
            continue
        score = 0
        for i in range(len(norm)):
            same = norm[labels == labels[i]]
            a = np.mean([np.linalg.norm(norm[i] - s) for s in same]) if len(same) > 1 else 0
            others = [np.mean([np.linalg.norm(norm[i] - o)
                              for o in norm[labels == li]])
                      for li in set(labels) if li != labels[i]]
            b = min(others) if others else 0
            score += (b - a) / max(a, b) if max(a, b) > 0 else 0
        score /= len(norm)

        if score > best_score:
            best_score = score
            best_labels = labels.tolist()
            best_k = k

    if best_labels is None:
        best_labels = [0] * len(features_list)

    # Describe each cluster
    clusters = {}
    for ci in range(best_k):
        members = [features_list[i] for i, l in enumerate(best_labels) if l == ci]
        if not members:
            continue
        durs = [m["duration_s"] for m in members]
        c1a = [m["mean_amps"]["c1"] for m in members]
        c2a = [m["mean_amps"]["c2"] for m in members]
        sps = [m["mean_spread"] for m in members]
        rats = [m["amp_ratio_c1c2"] for m in members]
        trends = [m["amp_trend"] for m in members]

        # Name the cluster
        mean_dur = np.mean(durs)
        mean_amp = np.mean(c1a + c2a)
        if mean_dur < 2.0:
            dur_name = "flash"
        elif mean_dur < 4.0:
            dur_name = "pulse"
        elif mean_dur < 8.0:
            dur_name = "wave"
        else:
            dur_name = "surge"

        if mean_amp > 5000:
            amp_name = "loud"
        elif mean_amp > 1000:
            amp_name = "clear"
        elif mean_amp > 300:
            amp_name = "soft"
        else:
            amp_name = "whisper"

        name = f"{amp_name}_{dur_name}"

        clusters[name] = {
            "id": ci,
            "name": name,
            "count": len(members),
            "pct": round(100 * len(members) / len(features_list), 1),
            "mean_duration": round(np.mean(durs), 1),
            "std_duration": round(np.std(durs), 1),
            "mean_c1_amp": round(np.mean(c1a), 0),
            "mean_c2_amp": round(np.mean(c2a), 0),
            "mean_spread": round(np.mean(sps), 1),
            "mean_amp_ratio": round(np.mean(rats), 3),
            "trends": {t: trends.count(t) for t in set(trends)},
            "member_indices": [i for i, l in enumerate(best_labels) if l == ci],
        }

    return clusters, best_labels, best_score


def main():
    ap = argparse.ArgumentParser(description="Vocabulary mapper: let it come to us")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=600)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"xor_vocab_mapper_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    print()
    print("=" * 78)
    print("  XOR VOCABULARY MAPPER v1 — LET IT COME TO US")
    print(f"  Drive: XOR two-tone L={LO_FREQ} Hz, T={HI_FREQ} Hz (TM 1)")
    print(f"  Duration: {args.duration}s ({args.duration/60:.1f} min)")
    print(f"  Mode: PURE PASSIVE — offsets 0 throughout, just listen")
    print(f"  Goal: catalog every engagement, extract signatures, find patterns")
    print("=" * 78)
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
    print(f"\n  Starting XOR drive (offsets 0, pure listen)...")
    start_xor_drive(ser)
    time.sleep(2.0)

    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)
    ser.reset_input_buffer()

    stream_start = time.time()

    # === COLLECTION LOOP ===
    all_samples = []
    recent = deque()

    engagements = []        # list of raw sample lists per engagement
    current_engagement = []
    was_engaged = False
    last_check = time.time()
    last_print = time.time()
    engage_count = 0
    last_disengage_wall = stream_start

    print(f"\n  Listening...")

    while time.time() - stream_start < args.duration:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    s = json.loads(line)
                    wall = time.time() - stream_start
                    s["_wall"] = wall
                    all_samples.append(s)
                    recent.append(s)
                    while recent and (wall - recent[0]["_wall"]) > DETECT_WINDOW:
                        recent.popleft()

                    if was_engaged:
                        current_engagement.append(s)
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
                current_engagement = list(recent)
                was_engaged = True

            elif not engaged and was_engaged:
                if len(current_engagement) >= 100:
                    engagements.append(current_engagement)
                current_engagement = []
                was_engaged = False
                last_disengage_wall = now - stream_start

            was_engaged = engaged

        if now - last_print >= 30:
            elapsed = now - stream_start
            eng_str = "ENGAGED" if was_engaged else "quiet"
            print(f"    {elapsed:.0f}s / {args.duration:.0f}s"
                  f"  ({len(all_samples)} samples, {eng_str},"
                  f"  {engage_count} engagements, {len(engagements)} captured)")
            last_print = now

    # Capture final engagement if still going
    if was_engaged and len(current_engagement) >= 100:
        engagements.append(current_engagement)

    ser.write(b"g\n")
    time.sleep(0.05)
    ser.read(ser.in_waiting)
    ser.close()

    print(f"\n  Collection done: {len(all_samples)} samples,"
          f" {len(engagements)} engagements captured")

    # === FEATURE EXTRACTION ===
    print(f"\n  Extracting features from {len(engagements)} engagements...")
    features = []
    for i, eng_samples in enumerate(engagements):
        f = analyze_engagement(eng_samples, stream_start)
        if f:
            # Add inter-event gap
            if i > 0 and len(features) > 0:
                f["gap_before_s"] = round(
                    f["start_wall"] - (features[-1]["start_wall"]
                                       + features[-1]["duration_s"]), 2)
            else:
                f["gap_before_s"] = 0
            f["index"] = len(features)
            features.append(f)

    print(f"    {len(features)} engagements with valid features")

    if not features:
        print("\n  No engagements captured. Try longer duration.")
        return

    # === STATISTICS ===
    durs = [f["duration_s"] for f in features]
    gaps = [f["gap_before_s"] for f in features if f["gap_before_s"] > 0]
    spreads = [f["mean_spread"] for f in features]
    ratios = [f["amp_ratio_c1c2"] for f in features]
    c1_amps = [f["mean_amps"]["c1"] for f in features]
    c2_amps = [f["mean_amps"]["c2"] for f in features]

    print(f"\n" + "=" * 78)
    print("  VOCABULARY MAPPER — ENGAGEMENT CATALOG")
    print("=" * 78)

    print(f"\n  OVERVIEW:")
    print(f"    Total engagements: {len(features)}")
    print(f"    Total time: {args.duration}s")
    print(f"    Engagement rate: ~{100 * sum(durs) / args.duration:.1f}%")
    print(f"    Mean duration: {np.mean(durs):.1f}s"
          f" (std {np.std(durs):.1f}s, range {min(durs):.1f}-{max(durs):.1f}s)")
    if gaps:
        print(f"    Mean gap: {np.mean(gaps):.1f}s"
              f" (std {np.std(gaps):.1f}s, range {min(gaps):.1f}-{max(gaps):.1f}s)")
    print(f"    Mean c1-c2 spread: {np.mean(spreads):.1f}°"
          f" (range {min(spreads):.1f}-{max(spreads):.1f}°)")
    print(f"    Mean c1/c2 ratio: {np.mean(ratios):.3f}"
          f" (range {min(ratios):.3f}-{max(ratios):.3f})")

    # Trend distribution
    trends = [f["amp_trend"] for f in features]
    trend_counts = {t: trends.count(t) for t in set(trends)}
    print(f"    Amplitude trends: {trend_counts}")

    # === CLUSTERING ===
    print(f"\n  CLUSTERING engagements...")
    if len(features) >= 3:
        clusters, labels, score = cluster_engagements(features)
        print(f"    Found {len(clusters)} types (silhouette={score:.3f}):")
        for name, c in sorted(clusters.items(), key=lambda x: -x[1]["count"]):
            print(f"\n    TYPE '{name}' ({c['count']} events, {c['pct']}%):")
            print(f"      Duration: {c['mean_duration']}s ±{c['std_duration']}s")
            print(f"      c1 amp: {c['mean_c1_amp']:.0f},"
                  f" c2 amp: {c['mean_c2_amp']:.0f}")
            print(f"      c1/c2 ratio: {c['mean_amp_ratio']:.3f}")
            print(f"      Spread: {c['mean_spread']}°")
            print(f"      Trends: {c['trends']}")
    else:
        clusters = {}
        labels = [0] * len(features)
        score = 0
        print(f"    Too few engagements to cluster")

    # === ENGAGEMENT CATALOG ===
    print(f"\n  FULL CATALOG:")
    print(f"  {'#':>3}  {'dur':>5}  {'gap':>5}  {'c1amp':>6}  {'c2amp':>6}"
          f"  {'ratio':>5}  {'spread':>6}  {'c1dft':>5}  {'c2dft':>5}"
          f"  {'trend':>7}  {'type':>15}")

    for i, f in enumerate(features):
        cname = ""
        if clusters:
            for name, c in clusters.items():
                if i in c["member_indices"]:
                    cname = name
                    break
        print(f"  {i+1:>3}"
              f"  {f['duration_s']:>5.1f}"
              f"  {f['gap_before_s']:>5.1f}"
              f"  {f['mean_amps']['c1']:>6.0f}"
              f"  {f['mean_amps']['c2']:>6.0f}"
              f"  {f['amp_ratio_c1c2']:>5.3f}"
              f"  {f['mean_spread']:>6.1f}"
              f"  {f['c1_drift_deg']:>5.0f}"
              f"  {f['c2_drift_deg']:>5.0f}"
              f"  {f['amp_trend']:>7}"
              f"  {cname:>15}")

    # === SEQUENCE ANALYSIS ===
    if len(features) >= 5:
        print(f"\n  SEQUENCE PATTERNS:")
        # Look at consecutive pairs — does one type tend to follow another?
        if clusters and len(clusters) >= 2:
            type_sequence = []
            for i, f in enumerate(features):
                for name, c in clusters.items():
                    if i in c["member_indices"]:
                        type_sequence.append(name)
                        break
            pairs = [(type_sequence[i], type_sequence[i+1])
                     for i in range(len(type_sequence)-1)]
            pair_counts = {}
            for p in pairs:
                pair_counts[p] = pair_counts.get(p, 0) + 1
            print(f"    Type transitions:")
            for (a, b), n in sorted(pair_counts.items(), key=lambda x: -x[1]):
                print(f"      {a} → {b}: {n}x")

        # Gap rhythm: is there regularity in inter-event intervals?
        if len(gaps) >= 4:
            gap_arr = np.array(gaps)
            cv = np.std(gap_arr) / np.mean(gap_arr) if np.mean(gap_arr) > 0 else 0
            print(f"\n    Gap rhythm: mean={np.mean(gaps):.1f}s,"
                  f" cv={cv:.2f}"
                  f" ({'regular' if cv < 0.5 else 'irregular' if cv < 1.0 else 'chaotic'})")

            # Check for alternating pattern in durations
            durs_arr = np.array(durs)
            if len(durs_arr) >= 4:
                diffs = np.diff(durs_arr)
                sign_changes = np.sum(np.diff(np.sign(diffs)) != 0)
                alternating = sign_changes / (len(diffs) - 1) if len(diffs) > 1 else 0
                print(f"    Duration alternation: {alternating:.2f}"
                      f" ({'alternating' if alternating > 0.6 else 'trending' if alternating < 0.3 else 'mixed'})")

    # Save
    save = {
        "manifest": {
            "script": "xor_vocab_mapper_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "lo_freq_hz": LO_FREQ,
            "hi_freq_hz": HI_FREQ,
            "diff_freq_hz": DIFF_FREQ,
            "drive_mode": "XOR two-tone TM 1, TD 100, M 3, K 0",
            "duration_s": args.duration,
            "offsets": "zero throughout (pure passive)",
            "detect_window_s": DETECT_WINDOW,
            "detect_step_s": DETECT_STEP,
            "engage_threshold": ENGAGE_THRESHOLD,
            "micro_window_s": MICRO_WINDOW,
            "note": "Pure passive vocabulary mapping. XOR drive on, offsets 0, "
                    "just listen. Extract signatures from every engagement, "
                    "cluster into types, look for patterns.",
        },
        "noise_baseline": noise,
        "overview": {
            "n_engagements": len(features),
            "total_duration_s": args.duration,
            "engagement_pct": round(100 * sum(durs) / args.duration, 1),
            "mean_duration": round(np.mean(durs), 2),
            "std_duration": round(np.std(durs), 2),
            "mean_gap": round(np.mean(gaps), 2) if gaps else 0,
            "std_gap": round(np.std(gaps), 2) if gaps else 0,
            "mean_spread": round(np.mean(spreads), 1),
            "trend_distribution": trend_counts,
        },
        "clusters": clusters if clusters else {},
        "cluster_labels": labels,
        "cluster_score": round(score, 4) if score else 0,
        "engagements": features,
    }

    out = data_dir / "xor_vocab_mapper_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 78)


if __name__ == "__main__":
    main()
