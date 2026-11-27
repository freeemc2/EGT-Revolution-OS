#!/usr/bin/env python3
"""xor_validation_v2.py — RANDOMIZED BLOCK VALIDATION TEST v2.

Changes from v1:
  - 60s blocks (was 20s) — matches prior sweep durations
  - 10s settle (was 5s) — cleaner state reset between conditions
  - Multi-frequency lock-in on EVERY block: 1-10 Hz in 1 Hz steps
    to investigate WHERE the B signal lives in frequency space
  - Also locks in at 16 Hz (drive fundamental) and 20 Hz (second tone)

Design:
  3 conditions, 8 blocks each, RANDOMIZED order (24 blocks total):
    A  XOR ON    — L=16, T=20, TM 1, M=3, TD 100, K=0, offsets 0
    B  TONE CTRL — L=16, TM 0 (single-tone, no beat), M=3, TD 100, K=0
    C  DRIVE OFF — x (stop drive), M=0

  Each block: 60s measurement + 10s settle.
  Lock-in at 1-10, 16, 20 Hz on ALL conditions.
  Threshold set from drive-off blocks BEFORE scoring.
  Sealed prediction written before hardware runs.

Usage:
  python xor_validation_v2.py --port COM10
"""
import argparse, json, time, sys, math, random, hashlib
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
DIFF_FREQ = HI_FREQ - LO_FREQ

LOCKIN_FREQS = list(range(1, 11)) + [16, 20]

BLOCKS_PER_CONDITION = 8
BLOCK_DURATION = 60
SETTLE_TIME = 10
WINDOW_S = 2.0
STEP_S = 1.0

CONDITIONS = {
    "A_xor_on": {"tm": 1, "m": 3, "lo": LO_FREQ, "hi": HI_FREQ, "td": 100, "k": 0},
    "B_tone_ctrl": {"tm": 0, "m": 3, "lo": LO_FREQ, "hi": None, "td": 100, "k": 0},
    "C_drive_off": {"tm": None, "m": 0, "lo": None, "hi": None, "td": None, "k": None},
}


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def phase_diff(a, b):
    d = a - b
    return math.degrees(math.atan2(math.sin(math.radians(d)),
                                    math.cos(math.radians(d))))


def start_condition(ser, cond_key):
    cmd(ser, "x", 0.5)
    time.sleep(0.3)

    cond = CONDITIONS[cond_key]

    if cond_key == "C_drive_off":
        return

    if cond["tm"] == 1:
        cmd(ser, "x", 0.3)
        cmd(ser, f"TD {cond['td']}", 0.2)
        cmd(ser, f"TM {cond['tm']}", 0.2)
        cmd(ser, f"M {cond['m']}", 0.2)
        cmd(ser, f"K {cond['k']}", 0.2)
        cmd(ser, "O 0 0", 0.2)
        cmd(ser, "O 1 0", 0.2)
        cmd(ser, "O 2 0", 0.2)
        cmd(ser, f"T {cond['hi']}", 0.2)
        cmd(ser, f"L {cond['lo']}", 0.8)
    elif cond["tm"] == 0:
        cmd(ser, f"TD {cond['td']}", 0.2)
        cmd(ser, "TM 0", 0.2)
        cmd(ser, f"M {cond['m']}", 0.2)
        cmd(ser, f"K {cond['k']}", 0.2)
        cmd(ser, "O 0 0", 0.2)
        cmd(ser, "O 1 0", 0.2)
        cmd(ser, "O 2 0", 0.2)
        cmd(ser, f"L {cond['lo']}", 0.8)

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


def collect_samples(ser, duration_s):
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
        if now - last_print >= 20:
            print(f"      {now - t0:.0f}s / {duration_s}s ({len(samples)} samples)")
            last_print = now

    ser.write(b"g\n")
    time.sleep(0.1)
    ser.read(ser.in_waiting)

    return samples


def analyze_block(samples):
    if len(samples) < 200:
        return {"error": "too few samples", "n_samples": len(samples)}

    wall = np.array([s["_wall"] for s in samples])
    t_min, t_max = wall.min(), wall.max()
    duration = t_max - t_min

    n_windows = int((duration - WINDOW_S) / STEP_S) + 1
    windows = []

    for wi in range(n_windows):
        t_start = t_min + wi * STEP_S
        t_end = t_start + WINDOW_S
        mask = (wall >= t_start) & (wall < t_end)
        win = [samples[i] for i in range(len(samples)) if mask[i]]
        if len(win) < 100:
            continue

        w = {"t": round(t_start + WINDOW_S / 2, 2)}

        for freq_hz in LOCKIN_FREQS:
            for ci in range(3):
                amp, phi = fast_lockin(win, freq_hz, ci)
                w[f"c{ci}_amp_{freq_hz}hz"] = round(amp, 2)
                w[f"c{ci}_phi_{freq_hz}hz"] = round(phi, 2)

        for ci in range(3):
            w[f"c{ci}_amp"] = w[f"c{ci}_amp_{DIFF_FREQ}hz"]
            w[f"c{ci}_phi"] = w[f"c{ci}_phi_{DIFF_FREQ}hz"]

        for ci in range(3):
            vals = np.array([s["ch"][ci] for s in win], dtype=np.float64)
            w[f"c{ci}_raw_std"] = round(float(np.std(vals)), 1)
            w[f"c{ci}_raw_mean"] = round(float(np.mean(vals)), 1)

        total = sum(w[f"c{ci}_amp"] for ci in range(3))
        if total > 0:
            for ci in range(3):
                w[f"c{ci}_frac"] = round(w[f"c{ci}_amp"] / total, 3)
        else:
            for ci in range(3):
                w[f"c{ci}_frac"] = 0

        w["c1c2_spread"] = round(abs(phase_diff(w["c1_phi"], w["c2_phi"])), 1)

        windows.append(w)

    return {
        "n_samples": len(samples),
        "n_windows": len(windows),
        "windows": windows,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    seed = args.seed if args.seed is not None else int(time.time()) % 100000
    rng = random.Random(seed)

    schedule = []
    for cond_key in CONDITIONS:
        for rep in range(BLOCKS_PER_CONDITION):
            schedule.append({"condition": cond_key, "rep": rep})
    rng.shuffle(schedule)

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"xor_validation_v2_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total_blocks = len(schedule)
    total_time = total_blocks * (BLOCK_DURATION + SETTLE_TIME)

    print()
    print("=" * 78)
    print("  XOR VALIDATION TEST v2 — RANDOMIZED BLOCK + MULTI-FREQ LOCK-IN")
    print(f"  Question: Is engagement real? Where does the B signal live?")
    print(f"  Conditions:")
    print(f"    A  XOR ON:    L={LO_FREQ}, T={HI_FREQ}, TM 1, M=3, TD 100")
    print(f"    B  TONE CTRL: L={LO_FREQ}, TM 0 (single-tone, no beat), M=3")
    print(f"    C  DRIVE OFF: no drive signal")
    print(f"  Blocks: {BLOCKS_PER_CONDITION} per condition = {total_blocks} total")
    print(f"  Each block: {BLOCK_DURATION}s measurement + {SETTLE_TIME}s settle")
    print(f"  Lock-in frequencies: {LOCKIN_FREQS} Hz")
    print(f"  Primary analysis: lock-in at {DIFF_FREQ} Hz")
    print(f"  Windows: {WINDOW_S}s, step {STEP_S}s")
    print(f"  Randomization seed: {seed}")
    print("=" * 78)
    print(f"  Total: {total_time}s ({total_time/60:.1f} min)")
    print(f"  Output: {data_dir}")
    print("=" * 78)

    # === SEALED PREDICTION ===
    prediction = {
        "sealed_before_run": True,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "seed": seed,
        "version": "v2",
        "changes_from_v1": "60s blocks (was 20s), 10s settle (was 5s), multi-freq lock-in",
        "protocol": (
            "Threshold = max lock-in amplitude across ALL drive-off (C) windows "
            "for each channel at 4 Hz. A window is 'engaged' if ALL THREE channels "
            "exceed their respective thresholds. Thresholds computed from C blocks "
            "BEFORE scoring A or B."
        ),
        "predictions": {
            "C_drive_off": {
                "expected_engagement_pct": 0.0,
                "reasoning": "By construction: threshold = max(C).",
            },
            "B_tone_ctrl": {
                "expected_4hz_engagement_pct": "< 3%",
                "expected_16hz_signal": "PRESENT (drive fundamental)",
                "expected_4hz_signal": "NEAR ZERO if XOR beat is real, NONZERO if 4 Hz is coil resonance",
                "reasoning": (
                    "Single-tone 16 Hz. No beat. If B shows 4 Hz signal, "
                    "it is NOT from XOR beating. Multi-freq lock-in will reveal "
                    "whether B's 4 Hz is broadband (noise) or narrowband (resonance)."
                ),
            },
            "A_xor_on": {
                "expected_engagement_pct": "10-30%",
                "expected_4hz_signal": "STRONG (XOR beat at diff=4 Hz)",
                "expected_16hz_signal": "PRESENT (drive fundamental, XOR cancels it partially)",
                "reasoning": (
                    "60s blocks match prior sweep durations. M=3 gave 13.8% "
                    "in amp sweep (60s), 27.6% in TD sweep (60s, TD=100). "
                    "v1 got 6.7% in 20s blocks — expect recovery with 60s."
                ),
            },
        },
        "b_signal_investigation": {
            "question": "Is B's 4 Hz signal broadband noise or narrowband resonance?",
            "test": (
                "Compare B's lock-in amplitude at 4 Hz vs other frequencies (1-10 Hz). "
                "If 4 Hz is special (peak in spectrum), it's resonance. "
                "If all frequencies are similar, it's broadband noise."
            ),
        },
        "decision_rule": (
            "REAL if A >> B ≈ C at 4 Hz AND A's 4 Hz is specifically elevated "
            "above A's other frequencies. "
            "ARTIFACT if A ≈ B at 4 Hz. "
            "NOISE if A ≈ B ≈ C at all frequencies. "
            "Significance: A must exceed B by at least 3× at 4 Hz."
        ),
    }

    pred_hash = hashlib.sha256(json.dumps(prediction, sort_keys=True).encode()).hexdigest()[:16]
    prediction["sha256_prefix"] = pred_hash

    pred_file = data_dir / "sealed_prediction.json"
    with open(pred_file, "w") as fh:
        json.dump(prediction, fh, indent=2)
    print(f"\n  SEALED PREDICTION written: {pred_file}")
    print(f"  SHA-256 prefix: {pred_hash}")

    if not args.no_prompt:
        input("\n  Press Enter to start hardware run...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    print(f"\n  Running {total_blocks} randomized blocks...")
    print(f"  Schedule: {[s['condition'] for s in schedule]}")

    all_blocks = []
    for bi, block in enumerate(schedule):
        cond = block["condition"]
        rep = block["rep"]
        label = {"A_xor_on": "A XOR-ON", "B_tone_ctrl": "B TONE-CTRL", "C_drive_off": "C DRIVE-OFF"}[cond]

        print(f"\n  Block {bi+1}/{total_blocks}: {label} (rep {rep+1})")

        start_condition(ser, cond)
        time.sleep(2.0)

        samples = collect_samples(ser, BLOCK_DURATION)
        analysis = analyze_block(samples)

        cmd(ser, "x", 0.5)

        block_result = {
            "block_index": bi,
            "condition": cond,
            "rep": rep,
            "n_samples": analysis["n_samples"],
            "n_windows": analysis.get("n_windows", 0),
            "windows": analysis.get("windows", []),
        }
        all_blocks.append(block_result)

        n_win = analysis.get("n_windows", 0)
        if n_win > 0:
            print(f"    {analysis['n_samples']} samples, {n_win} windows")
            for ci in range(3):
                amps_4 = [w[f"c{ci}_amp_4hz"] for w in analysis["windows"]]
                amps_16 = [w[f"c{ci}_amp_16hz"] for w in analysis["windows"]]
                print(f"    c{ci}: 4Hz mean={np.mean(amps_4):.1f} max={np.max(amps_4):.1f} | "
                      f"16Hz mean={np.mean(amps_16):.1f} max={np.max(amps_16):.1f}")
        else:
            print(f"    {analysis.get('n_samples', 0)} samples, no valid windows")

        if bi < total_blocks - 1:
            print(f"    Settling {SETTLE_TIME}s...")
            time.sleep(SETTLE_TIME)

    ser.close()

    # === SCORING ===
    print(f"\n" + "=" * 78)
    print("  SCORING — THRESHOLD FROM DRIVE-OFF BLOCKS (at 4 Hz)")
    print("=" * 78)

    c_windows = []
    for b in all_blocks:
        if b["condition"] == "C_drive_off":
            c_windows.extend(b["windows"])

    if len(c_windows) == 0:
        print("  ERROR: No drive-off windows!")
        return

    thresholds = {}
    for ci in range(3):
        amps = [w[f"c{ci}_amp"] for w in c_windows]
        mx = max(amps)
        mn = np.mean(amps)
        sd = np.std(amps)
        thresholds[ci] = {"max": round(mx, 2), "mean": round(mn, 2),
                          "std": round(sd, 2), "threshold": round(mx, 2)}
        print(f"  c{ci} drive-off @4Hz: mean={mn:.1f}, std={sd:.1f}, max={mx:.1f} → threshold={mx:.1f}")

    print(f"\n  Engagement: ALL THREE channels > drive-off max at 4 Hz")

    cond_stats = {}
    for cond_key in ["C_drive_off", "B_tone_ctrl", "A_xor_on"]:
        cond_blocks = [b for b in all_blocks if b["condition"] == cond_key]
        cond_windows = []
        for b in cond_blocks:
            cond_windows.extend(b["windows"])

        n_total = len(cond_windows)
        if n_total == 0:
            print(f"\n  {cond_key}: no windows")
            continue

        n_engaged = sum(1 for w in cond_windows
                        if all(w[f"c{ci}_amp"] > thresholds[ci]["threshold"] for ci in range(3)))
        eng_pct = 100 * n_engaged / n_total

        label = {"A_xor_on": "A XOR-ON", "B_tone_ctrl": "B TONE-CTRL", "C_drive_off": "C DRIVE-OFF"}[cond_key]
        print(f"\n  {label}: {n_engaged}/{n_total} windows engaged = {eng_pct:.1f}%")

        for ci in range(3):
            a4 = [w[f"c{ci}_amp"] for w in cond_windows]
            print(f"    c{ci} @4Hz: mean={np.mean(a4):.1f}, std={np.std(a4):.1f}, "
                  f"max={np.max(a4):.1f}, median={np.median(a4):.1f}")

        per_block = []
        for b in cond_blocks:
            bw = b["windows"]
            if not bw:
                per_block.append(0)
                continue
            be = sum(1 for w in bw if all(w[f"c{ci}_amp"] > thresholds[ci]["threshold"] for ci in range(3)))
            per_block.append(100 * be / len(bw))
        print(f"    Per-block: {[f'{p:.0f}%' for p in per_block]}")

        cond_stats[cond_key] = {"engaged": n_engaged, "total": n_total, "pct": round(eng_pct, 1),
                                "per_block": [round(p, 1) for p in per_block]}

    # === B SIGNAL INVESTIGATION — MULTI-FREQ SPECTRUM ===
    print(f"\n" + "=" * 78)
    print("  B SIGNAL INVESTIGATION — LOCK-IN SPECTRUM (c1+c2 mean amp)")
    print("=" * 78)

    for cond_key in ["C_drive_off", "B_tone_ctrl", "A_xor_on"]:
        cond_windows = []
        for b in all_blocks:
            if b["condition"] == cond_key:
                cond_windows.extend(b["windows"])
        if not cond_windows:
            continue

        label = {"A_xor_on": "A", "B_tone_ctrl": "B", "C_drive_off": "C"}[cond_key]
        freqs_line = []
        for freq_hz in LOCKIN_FREQS:
            c1_mean = np.mean([w[f"c1_amp_{freq_hz}hz"] for w in cond_windows])
            c2_mean = np.mean([w[f"c2_amp_{freq_hz}hz"] for w in cond_windows])
            freqs_line.append((freq_hz, round(c1_mean + c2_mean, 1)))

        print(f"\n  {label}:")
        for freq_hz, total_amp in freqs_line:
            bar = "#" * int(total_amp / 10)
            marker = " <-- diff" if freq_hz == DIFF_FREQ else (" <-- drive" if freq_hz == LO_FREQ else "")
            print(f"    {freq_hz:>2} Hz: {total_amp:>8.1f}  {bar}{marker}")

    # === PHASE ANALYSIS ===
    print(f"\n  PHASE (engaged windows):")
    for cond_key in ["A_xor_on", "B_tone_ctrl"]:
        cond_windows = []
        for b in all_blocks:
            if b["condition"] == cond_key:
                cond_windows.extend(b["windows"])
        engaged = [w for w in cond_windows
                   if all(w[f"c{ci}_amp"] > thresholds[ci]["threshold"] for ci in range(3))]
        if not engaged:
            continue
        label = {"A_xor_on": "A", "B_tone_ctrl": "B"}[cond_key]
        spreads = [w["c1c2_spread"] for w in engaged]
        c0f = [w.get("c0_frac", 0) for w in engaged]
        print(f"  {label}: n={len(engaged)}, c1-c2 spread={np.mean(spreads):.1f}° "
              f"(std {np.std(spreads):.1f}°), c0 frac={np.mean(c0f):.3f}")

    # === VERDICT ===
    print(f"\n" + "=" * 78)
    print("  VERDICT")
    print("=" * 78)

    c_rate = cond_stats.get("C_drive_off", {}).get("pct", 0)
    b_rate = cond_stats.get("B_tone_ctrl", {}).get("pct", 0)
    a_rate = cond_stats.get("A_xor_on", {}).get("pct", 0)

    print(f"  C (drive off):  {c_rate:.1f}%")
    print(f"  B (tone ctrl):  {b_rate:.1f}%")
    print(f"  A (XOR on):     {a_rate:.1f}%")

    if b_rate > 0:
        ratio_ab = a_rate / b_rate
        print(f"\n  A/B ratio: {ratio_ab:.1f}x")
    elif a_rate > 0:
        ratio_ab = float('inf')
        print(f"\n  A/B ratio: inf (B=0)")
    else:
        ratio_ab = 0
        print(f"\n  A/B ratio: 0/0")

    if a_rate > 3 * max(b_rate, 0.1) and b_rate <= 2 * max(c_rate, 0.1):
        verdict = "REAL — A >> B ≈ C. XOR engagement is real coupling at 4 Hz."
    elif a_rate > 3 * max(b_rate, 0.1):
        verdict = f"REAL (with caveat: B={b_rate:.1f}% > C={c_rate:.1f}%). A >> B but B > C."
    elif a_rate > 0 and b_rate > 0 and abs(a_rate - b_rate) / max(a_rate, b_rate) < 0.5:
        verdict = "ARTIFACT — A ≈ B. Drive creates 4 Hz regardless of XOR mode."
    elif a_rate < 5 and b_rate < 5:
        verdict = "NOISE — A ≈ B ≈ C near zero."
    else:
        verdict = f"INCONCLUSIVE — A={a_rate:.1f}%, B={b_rate:.1f}%, C={c_rate:.1f}%."

    print(f"\n  >>> {verdict}")
    print("=" * 78)

    # === SAVE ===
    save = {
        "manifest": {
            "script": "xor_validation_v2.py", "version": "2.0", "timestamp": ts,
            "firmware": fw, "port": args.port, "seed": seed,
            "lo_freq_hz": LO_FREQ, "hi_freq_hz": HI_FREQ, "diff_freq_hz": DIFF_FREQ,
            "lockin_freqs": LOCKIN_FREQS,
            "blocks_per_condition": BLOCKS_PER_CONDITION,
            "block_duration_s": BLOCK_DURATION, "settle_s": SETTLE_TIME,
            "window_s": WINDOW_S, "step_s": STEP_S,
            "changes_from_v1": "60s blocks, 10s settle, multi-freq lock-in",
        },
        "sealed_prediction": prediction,
        "schedule": [{"block": bi, "condition": s["condition"], "rep": s["rep"]}
                     for bi, s in enumerate(schedule)],
        "thresholds": {f"c{ci}": thresholds[ci] for ci in range(3)},
        "scoring": cond_stats,
        "verdict": verdict,
        "blocks": all_blocks,
    }

    out = data_dir / "xor_validation_v2.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print(f"  Sealed prediction SHA-256: {pred_hash}")
    print("=" * 78)


if __name__ == "__main__":
    main()
