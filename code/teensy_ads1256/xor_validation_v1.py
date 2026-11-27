#!/usr/bin/env python3
"""xor_validation_v1.py — RANDOMIZED BLOCK VALIDATION TEST.

Question: Is 'engagement' real coupling, or threshold-crossing on a drifting
ADC noise floor?

Design:
  3 conditions, 10 blocks each, RANDOMIZED order (30 blocks total):
    A  XOR ON    — L=16, T=20, TM 1, M=3, TD 100, K=0, offsets 0
    B  TONE CTRL — L=16, TM 0 (single-tone, no beat), M=3, TD 100, K=0
    C  DRIVE OFF — x (stop drive), M=0

  Each block: 20s measurement, 5s settle gap.
  Lock-in at 4 Hz on ALL conditions identically.
  Threshold set from drive-off blocks BEFORE scoring XOR.

  Sealed prediction written to file before hardware runs.

Usage:
  python xor_validation_v1.py --port COM10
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

BLOCKS_PER_CONDITION = 10
BLOCK_DURATION = 20
SETTLE_TIME = 5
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
        for ci in range(3):
            amp, phi = fast_lockin(win, DIFF_FREQ, ci)
            w[f"c{ci}_amp"] = round(amp, 2)
            w[f"c{ci}_phi"] = round(phi, 2)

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
    data_dir = Path(__file__).parent / "data" / f"xor_validation_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total_blocks = len(schedule)
    total_time = total_blocks * (BLOCK_DURATION + SETTLE_TIME)

    print()
    print("=" * 78)
    print("  XOR VALIDATION TEST v1 — RANDOMIZED BLOCK DESIGN")
    print(f"  Question: Is engagement real or threshold-crossing on drift?")
    print(f"  Conditions:")
    print(f"    A  XOR ON:    L={LO_FREQ}, T={HI_FREQ}, TM 1, M=3, TD 100")
    print(f"    B  TONE CTRL: L={LO_FREQ}, TM 0 (single-tone, no beat), M=3")
    print(f"    C  DRIVE OFF: no drive signal")
    print(f"  Blocks: {BLOCKS_PER_CONDITION} per condition = {total_blocks} total")
    print(f"  Each block: {BLOCK_DURATION}s measurement + {SETTLE_TIME}s settle")
    print(f"  Analysis: {WINDOW_S}s windows, {STEP_S}s step, lock-in at {DIFF_FREQ} Hz")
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
        "protocol": (
            "Threshold = max lock-in amplitude across ALL drive-off (C) windows "
            "for each channel. A window is 'engaged' if ALL THREE channels exceed "
            "their respective thresholds. Thresholds are computed from C blocks "
            "BEFORE scoring A or B blocks."
        ),
        "predictions": {
            "C_drive_off": {
                "expected_engagement_pct": 0.0,
                "reasoning": (
                    "By construction: threshold is set from these blocks. "
                    "No window in C can exceed a threshold defined as the max of C."
                ),
            },
            "B_tone_ctrl": {
                "expected_engagement_pct": "< 5%",
                "reasoning": (
                    "Single-tone at 16 Hz produces no beat at 4 Hz. Lock-in at 4 Hz "
                    "should see only broadband ADC noise floor, similar to drive-off. "
                    "If B shows engagement, the 4 Hz signal is NOT from XOR beating "
                    "and may be ADC artifact or coil self-resonance."
                ),
            },
            "A_xor_on": {
                "expected_engagement_pct": "10-40%",
                "reasoning": (
                    "If the XOR beat is real coupling, A should show engagement "
                    "consistent with prior runs (13.8% at M=3 offsets=0). "
                    "If engagement is noise, A ≈ B ≈ C."
                ),
            },
        },
        "decision_rule": (
            "REAL if A >> B ≈ C (A engagement rate significantly above both controls). "
            "ARTIFACT if A ≈ B >> C (the drive itself creates 4 Hz regardless of mode). "
            "NOISE if A ≈ B ≈ C (threshold crossing on drift). "
            "Significance: A must exceed B by at least 3× engagement rate, and B must "
            "be within 2× of C."
        ),
    }

    pred_hash = hashlib.sha256(json.dumps(prediction, sort_keys=True).encode()).hexdigest()[:16]
    prediction["sha256_prefix"] = pred_hash

    pred_file = data_dir / "sealed_prediction.json"
    with open(pred_file, "w") as fh:
        json.dump(prediction, fh, indent=2)
    print(f"\n  SEALED PREDICTION written: {pred_file}")
    print(f"  SHA-256 prefix: {pred_hash}")
    print(f"  Decision rule: REAL if A >> B ≈ C")

    if not args.no_prompt:
        input("\n  Press Enter to start hardware run...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    print(f"\n  Running {total_blocks} randomized blocks...")
    print(f"  Schedule (first 10): {[s['condition'] for s in schedule[:10]]}")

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
            amps = {ci: [w[f"c{ci}_amp"] for w in analysis["windows"]] for ci in range(3)}
            print(f"    {analysis['n_samples']} samples, {n_win} windows")
            for ci in range(3):
                print(f"    c{ci}: mean_amp={np.mean(amps[ci]):.1f}, max={np.max(amps[ci]):.1f}")
        else:
            print(f"    {analysis.get('n_samples', 0)} samples, no valid windows")

        if bi < total_blocks - 1:
            print(f"    Settling {SETTLE_TIME}s...")
            time.sleep(SETTLE_TIME)

    ser.close()

    # === SCORING ===
    print(f"\n" + "=" * 78)
    print("  SCORING — THRESHOLD FROM DRIVE-OFF BLOCKS")
    print("=" * 78)

    c_windows = []
    for b in all_blocks:
        if b["condition"] == "C_drive_off":
            c_windows.extend(b["windows"])

    if len(c_windows) == 0:
        print("  ERROR: No drive-off windows collected!")
        return

    thresholds = {}
    for ci in range(3):
        amps = [w[f"c{ci}_amp"] for w in c_windows]
        mx = max(amps)
        mn = np.mean(amps)
        sd = np.std(amps)
        thresholds[ci] = {
            "max": round(mx, 2),
            "mean": round(mn, 2),
            "std": round(sd, 2),
            "threshold": round(mx, 2),
        }
        print(f"  c{ci} drive-off: mean={mn:.1f}, std={sd:.1f}, max={mx:.1f} → threshold={mx:.1f}")

    print(f"\n  Engagement rule: ALL THREE channels > their drive-off max")

    for cond_key in ["C_drive_off", "B_tone_ctrl", "A_xor_on"]:
        cond_blocks = [b for b in all_blocks if b["condition"] == cond_key]
        cond_windows = []
        for b in cond_blocks:
            cond_windows.extend(b["windows"])

        n_total = len(cond_windows)
        if n_total == 0:
            print(f"\n  {cond_key}: no windows")
            continue

        n_engaged = 0
        for w in cond_windows:
            if all(w[f"c{ci}_amp"] > thresholds[ci]["threshold"] for ci in range(3)):
                n_engaged += 1

        eng_pct = 100 * n_engaged / n_total

        all_amps = {ci: [w[f"c{ci}_amp"] for w in cond_windows] for ci in range(3)}

        label = {"A_xor_on": "A XOR-ON", "B_tone_ctrl": "B TONE-CTRL", "C_drive_off": "C DRIVE-OFF"}[cond_key]
        print(f"\n  {label}: {n_engaged}/{n_total} windows engaged = {eng_pct:.1f}%")
        for ci in range(3):
            print(f"    c{ci}: mean={np.mean(all_amps[ci]):.1f}, "
                  f"std={np.std(all_amps[ci]):.1f}, "
                  f"max={np.max(all_amps[ci]):.1f}, "
                  f"median={np.median(all_amps[ci]):.1f}")

        per_block = []
        for b in cond_blocks:
            bw = b["windows"]
            if len(bw) == 0:
                per_block.append(0)
                continue
            be = sum(1 for w in bw if all(w[f"c{ci}_amp"] > thresholds[ci]["threshold"] for ci in range(3)))
            per_block.append(100 * be / len(bw))
        print(f"    Per-block engagement: {[f'{p:.0f}%' for p in per_block]}")

    # === PHASE ANALYSIS (engaged windows only) ===
    print(f"\n  PHASE ANALYSIS (engaged windows in A):")
    a_windows = []
    for b in all_blocks:
        if b["condition"] == "A_xor_on":
            a_windows.extend(b["windows"])
    a_engaged = [w for w in a_windows if all(w[f"c{ci}_amp"] > thresholds[ci]["threshold"] for ci in range(3))]

    if a_engaged:
        spreads = [w["c1c2_spread"] for w in a_engaged]
        c0_fracs = [w.get("c0_frac", 0) for w in a_engaged]
        print(f"  c1-c2 spread: mean={np.mean(spreads):.1f}°, "
              f"std={np.std(spreads):.1f}°, min={np.min(spreads):.1f}°")
        print(f"  c0 fraction: mean={np.mean(c0_fracs):.3f}, "
              f"std={np.std(c0_fracs):.3f}")
    else:
        print(f"  No engaged windows in A.")

    # Also check B engaged windows
    b_windows = []
    for b in all_blocks:
        if b["condition"] == "B_tone_ctrl":
            b_windows.extend(b["windows"])
    b_engaged = [w for w in b_windows if all(w[f"c{ci}_amp"] > thresholds[ci]["threshold"] for ci in range(3))]
    if b_engaged:
        spreads_b = [w["c1c2_spread"] for w in b_engaged]
        print(f"\n  B TONE-CTRL engaged phase:")
        print(f"  c1-c2 spread: mean={np.mean(spreads_b):.1f}°, "
              f"std={np.std(spreads_b):.1f}°")

    # === VERDICT ===
    print(f"\n" + "=" * 78)
    print("  VERDICT")
    print("=" * 78)

    c_eng = 0
    b_eng = 0
    a_eng = 0
    c_total = len([w for b in all_blocks if b["condition"] == "C_drive_off" for w in b["windows"]])
    b_total = len([w for b in all_blocks if b["condition"] == "B_tone_ctrl" for w in b["windows"]])
    a_total = len([w for b in all_blocks if b["condition"] == "A_xor_on" for w in b["windows"]])

    for b in all_blocks:
        for w in b["windows"]:
            eng = all(w[f"c{ci}_amp"] > thresholds[ci]["threshold"] for ci in range(3))
            if eng:
                if b["condition"] == "C_drive_off":
                    c_eng += 1
                elif b["condition"] == "B_tone_ctrl":
                    b_eng += 1
                elif b["condition"] == "A_xor_on":
                    a_eng += 1

    c_rate = 100 * c_eng / c_total if c_total else 0
    b_rate = 100 * b_eng / b_total if b_total else 0
    a_rate = 100 * a_eng / a_total if a_total else 0

    print(f"  C (drive off):  {c_rate:.1f}%")
    print(f"  B (tone ctrl):  {b_rate:.1f}%")
    print(f"  A (XOR on):     {a_rate:.1f}%")

    if a_rate > 0 and b_rate > 0:
        ratio_ab = a_rate / b_rate
    elif a_rate > 0:
        ratio_ab = float('inf')
    else:
        ratio_ab = 0

    if b_rate > 0 and c_rate > 0:
        ratio_bc = b_rate / c_rate
    elif b_rate > 0:
        ratio_bc = float('inf')
    else:
        ratio_bc = 0 if c_rate == 0 else 0

    print(f"\n  A/B ratio: {ratio_ab:.1f}x" if ratio_ab != float('inf') else f"\n  A/B ratio: inf (B=0)")
    print(f"  B/C ratio: {ratio_bc:.1f}x" if ratio_bc != float('inf') else f"  B/C ratio: inf (C=0)")

    if a_rate > 3 * max(b_rate, 0.1) and b_rate <= 2 * max(c_rate, 0.1):
        verdict = "REAL — A >> B ≈ C. XOR engagement is real coupling."
    elif a_rate > 0 and b_rate > 0 and abs(a_rate - b_rate) / max(a_rate, b_rate) < 0.5:
        verdict = "ARTIFACT — A ≈ B >> C. Drive creates 4 Hz regardless of mode."
    elif a_rate < 5 and b_rate < 5:
        verdict = "NOISE — A ≈ B ≈ C. Threshold crossing on drift."
    else:
        verdict = f"INCONCLUSIVE — A={a_rate:.1f}%, B={b_rate:.1f}%, C={c_rate:.1f}%."

    print(f"\n  >>> {verdict}")
    print("=" * 78)

    # === SAVE ===
    save = {
        "manifest": {
            "script": "xor_validation_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "seed": seed,
            "lo_freq_hz": LO_FREQ, "hi_freq_hz": HI_FREQ, "diff_freq_hz": DIFF_FREQ,
            "blocks_per_condition": BLOCKS_PER_CONDITION,
            "block_duration_s": BLOCK_DURATION,
            "settle_s": SETTLE_TIME,
            "window_s": WINDOW_S, "step_s": STEP_S,
        },
        "sealed_prediction": prediction,
        "schedule": [{"block": bi, "condition": s["condition"], "rep": s["rep"]} for bi, s in enumerate(schedule)],
        "thresholds": {f"c{ci}": thresholds[ci] for ci in range(3)},
        "scoring": {
            "C_drive_off": {"engaged": c_eng, "total": c_total, "pct": round(c_rate, 1)},
            "B_tone_ctrl": {"engaged": b_eng, "total": b_total, "pct": round(b_rate, 1)},
            "A_xor_on": {"engaged": a_eng, "total": a_total, "pct": round(a_rate, 1)},
        },
        "verdict": verdict,
        "blocks": [{k: v for k, v in b.items()} for b in all_blocks],
    }

    out = data_dir / "xor_validation_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print(f"  Sealed prediction SHA-256: {pred_hash}")
    print("=" * 78)


if __name__ == "__main__":
    main()
