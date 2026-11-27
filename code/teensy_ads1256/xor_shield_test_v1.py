#!/usr/bin/env python3
"""xor_shield_test_v1.py — SHIELDING TEST: does aluminum kill the broadband signal?

Run the validation protocol with ONE coil shielded in aluminum foil.
Compares shielded coil's broadband level to unshielded coils and to
the unshielded baseline from validation v2.

Design:
  2 conditions, 6 blocks each, RANDOMIZED (12 blocks total):
    A  XOR ON    — L=16, T=20, TM 1, M=3, TD 100, K=0, offsets 0
    C  DRIVE OFF — no drive

  Each block: 30s measurement + 10s settle.
  Multi-freq lock-in: 1-10, 16, 20 Hz.

  Which coil is shielded is logged in the manifest (user specifies).
  Compare shielded coil's spectrum to unshielded coils in same run,
  and to unshielded v2 baseline.

  If shielded coil drops to drive-off levels → EM coupling from drive.
  If shielded coil stays at ~620 → NOT EM coupling.

Usage:
  python xor_shield_test_v1.py --port COM10 --shielded c1
  python xor_shield_test_v1.py --port COM10 --shielded c2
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

BLOCKS_PER_CONDITION = 6
BLOCK_DURATION = 30
SETTLE_TIME = 10
WINDOW_S = 2.0
STEP_S = 1.0

CONDITIONS = {
    "A_xor_on": {"tm": 1, "m": 3, "lo": LO_FREQ, "hi": HI_FREQ, "td": 100, "k": 0},
    "C_drive_off": {"tm": None, "m": 0, "lo": None, "hi": None, "td": None, "k": None},
}


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def start_condition(ser, cond_key):
    cmd(ser, "x", 0.5)
    time.sleep(0.3)
    cond = CONDITIONS[cond_key]
    if cond_key == "C_drive_off":
        return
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
        if now - last_print >= 15:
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
            vals = np.array([s["ch"][ci] for s in win], dtype=np.float64)
            w[f"c{ci}_raw_std"] = round(float(np.std(vals)), 1)
            w[f"c{ci}_raw_mean"] = round(float(np.mean(vals)), 1)
        windows.append(w)
    return {"n_samples": len(samples), "n_windows": len(windows), "windows": windows}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--shielded", required=True, choices=["c0", "c1", "c2", "drive"],
                     help="Which coil is wrapped in aluminum foil")
    ap.add_argument("--shield-note", default="aluminum foil wrap",
                     help="Description of shielding method")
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
    data_dir = Path(__file__).parent / "data" / f"xor_shield_test_v1_{args.shielded}_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total_blocks = len(schedule)
    total_time = total_blocks * (BLOCK_DURATION + SETTLE_TIME)

    shielded_idx = {"c0": 0, "c1": 1, "c2": 2, "drive": -1}[args.shielded]

    print()
    print("=" * 78)
    print(f"  SHIELD TEST v1 — {args.shielded.upper()} SHIELDED ({args.shield_note})")
    print(f"  Question: Does aluminum kill the broadband signal on {args.shielded}?")
    print(f"  Conditions:")
    print(f"    A  XOR ON:    L={LO_FREQ}, T={HI_FREQ}, TM 1, M=3, TD 100")
    print(f"    C  DRIVE OFF: no drive signal")
    print(f"  Blocks: {BLOCKS_PER_CONDITION} per condition = {total_blocks} total")
    print(f"  Each block: {BLOCK_DURATION}s measurement + {SETTLE_TIME}s settle")
    print(f"  Lock-in frequencies: {LOCKIN_FREQS} Hz")
    print(f"  Seed: {seed}")
    print("=" * 78)
    print(f"  Total: {total_time}s ({total_time/60:.1f} min)")
    print(f"  Output: {data_dir}")
    print("=" * 78)

    prediction = {
        "sealed_before_run": True,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "seed": seed,
        "shielded_coil": args.shielded,
        "shield_method": args.shield_note,
        "v2_unshielded_baseline": {
            "A_mean_c1c2_broadband": "~620 counts (flat across all freq)",
            "C_mean_c1c2_broadband": "~10 counts",
        },
        "predictions": {
            "if_EM_coupling": (
                f"{args.shielded} amplitude under XOR drops from ~620 to near drive-off "
                f"levels (~10-50). Unshielded coils stay at ~620. Aluminum blocks "
                f"time-varying B-field via eddy currents."
            ),
            "if_NOT_EM_coupling": (
                f"{args.shielded} amplitude stays at ~620 despite aluminum shield. "
                f"The broadband signal path is not classical EM."
            ),
        },
        "decision_rule": (
            f"EM if shielded coil A-amplitude < 0.1× unshielded coils A-amplitude. "
            f"NOT EM if shielded coil A-amplitude > 0.5× unshielded coils A-amplitude."
        ),
    }

    pred_hash = hashlib.sha256(json.dumps(prediction, sort_keys=True).encode()).hexdigest()[:16]
    prediction["sha256_prefix"] = pred_hash

    pred_file = data_dir / "sealed_prediction.json"
    with open(pred_file, "w") as fh:
        json.dump(prediction, fh, indent=2)
    print(f"\n  SEALED PREDICTION written: {pred_file}")
    print(f"  SHA-256: {pred_hash}")

    if not args.no_prompt:
        input(f"\n  Confirm {args.shielded.upper()} is shielded, press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    print(f"\n  Running {total_blocks} randomized blocks...")

    all_blocks = []
    for bi, block in enumerate(schedule):
        cond = block["condition"]
        rep = block["rep"]
        label = {"A_xor_on": "A XOR-ON", "C_drive_off": "C DRIVE-OFF"}[cond]

        print(f"\n  Block {bi+1}/{total_blocks}: {label} (rep {rep+1})")

        start_condition(ser, cond)
        time.sleep(2.0)

        samples = collect_samples(ser, BLOCK_DURATION)
        analysis = analyze_block(samples)
        cmd(ser, "x", 0.5)

        block_result = {
            "block_index": bi, "condition": cond, "rep": rep,
            "n_samples": analysis["n_samples"],
            "n_windows": analysis.get("n_windows", 0),
            "windows": analysis.get("windows", []),
        }
        all_blocks.append(block_result)

        n_win = analysis.get("n_windows", 0)
        if n_win > 0:
            print(f"    {analysis['n_samples']} samples, {n_win} windows")
            for ci in range(3):
                amps = [np.mean([w[f"c{ci}_amp_{f}hz"] for f in LOCKIN_FREQS[:10]])
                        for w in analysis["windows"]]
                tag = " *** SHIELDED ***" if ci == shielded_idx else ""
                print(f"    c{ci}: broadband mean={np.mean(amps):.1f}, "
                      f"max={np.max(amps):.1f}{tag}")

        if bi < total_blocks - 1:
            print(f"    Settling {SETTLE_TIME}s...")
            time.sleep(SETTLE_TIME)

    ser.close()

    # === SCORING ===
    print(f"\n" + "=" * 78)
    print(f"  SHIELD TEST RESULTS — {args.shielded.upper()} SHIELDED")
    print("=" * 78)

    for cond_key in ["C_drive_off", "A_xor_on"]:
        cond_windows = []
        for b in all_blocks:
            if b["condition"] == cond_key:
                cond_windows.extend(b["windows"])
        if not cond_windows:
            continue

        label = {"A_xor_on": "A XOR-ON", "C_drive_off": "C DRIVE-OFF"}[cond_key]
        print(f"\n  {label} ({len(cond_windows)} windows):")

        for ci in range(3):
            tag = " *** SHIELDED ***" if ci == shielded_idx else ""
            print(f"\n    c{ci}{tag}:")

            for freq_hz in LOCKIN_FREQS:
                amps = [w[f"c{ci}_amp_{freq_hz}hz"] for w in cond_windows]
                print(f"      {freq_hz:>2} Hz: mean={np.mean(amps):>8.1f}, "
                      f"std={np.std(amps):>8.1f}, max={np.max(amps):>8.1f}")

            broadband = [np.mean([w[f"c{ci}_amp_{f}hz"] for f in LOCKIN_FREQS[:10]])
                         for w in cond_windows]
            print(f"      BROADBAND (1-10Hz avg): mean={np.mean(broadband):.1f}, "
                  f"std={np.std(broadband):.1f}")

            stds = [w[f"c{ci}_raw_std"] for w in cond_windows]
            print(f"      RAW STD: mean={np.mean(stds):.1f}")

    # === COMPARISON TABLE ===
    print(f"\n  COMPARISON — BROADBAND (1-10 Hz avg) BY COIL:")
    print(f"  {'':>4}  {'C off':>10}  {'A XOR':>10}  {'v2 unshielded':>14}  {'ratio':>8}")
    print(f"  " + "-" * 50)

    for ci in range(3):
        c_wins = [w for b in all_blocks if b["condition"] == "C_drive_off" for w in b["windows"]]
        a_wins = [w for b in all_blocks if b["condition"] == "A_xor_on" for w in b["windows"]]

        c_bb = np.mean([np.mean([w[f"c{ci}_amp_{f}hz"] for f in LOCKIN_FREQS[:10]]) for w in c_wins]) if c_wins else 0
        a_bb = np.mean([np.mean([w[f"c{ci}_amp_{f}hz"] for f in LOCKIN_FREQS[:10]]) for w in a_wins]) if a_wins else 0

        v2_ref = 310 if ci > 0 else 580
        ratio = a_bb / v2_ref if v2_ref > 0 else 0

        tag = " *SH*" if ci == shielded_idx else ""
        print(f"  c{ci}{tag:>3}  {c_bb:>10.1f}  {a_bb:>10.1f}  {v2_ref:>14.1f}  {ratio:>7.2f}x")

    # === VERDICT ===
    print(f"\n" + "=" * 78)
    print("  VERDICT")
    print("=" * 78)

    if shielded_idx >= 0:
        a_wins = [w for b in all_blocks if b["condition"] == "A_xor_on" for w in b["windows"]]
        sh_bb = np.mean([np.mean([w[f"c{shielded_idx}_amp_{f}hz"] for f in LOCKIN_FREQS[:10]])
                         for w in a_wins]) if a_wins else 0

        unsh_indices = [i for i in range(3) if i != shielded_idx]
        unsh_bb = np.mean([np.mean([w[f"c{ui}_amp_{f}hz"] for f in LOCKIN_FREQS[:10]])
                           for w in a_wins for ui in unsh_indices]) if a_wins else 0

        ratio = sh_bb / unsh_bb if unsh_bb > 0 else 0
        print(f"  Shielded ({args.shielded}): {sh_bb:.1f}")
        print(f"  Unshielded (others): {unsh_bb:.1f}")
        print(f"  Ratio: {ratio:.3f}")

        if ratio < 0.1:
            verdict = f"EM COUPLING — shield kills {args.shielded} signal ({ratio:.2f}x unshielded)"
        elif ratio > 0.5:
            verdict = f"NOT EM — {args.shielded} signal persists through aluminum ({ratio:.2f}x unshielded)"
        else:
            verdict = f"PARTIAL — {args.shielded} reduced but not eliminated ({ratio:.2f}x unshielded)"
    else:
        verdict = "DRIVE SHIELDED — compare coil signals to v2 baseline"

    print(f"\n  >>> {verdict}")
    print("=" * 78)

    save = {
        "manifest": {
            "script": "xor_shield_test_v1.py", "version": "1.0", "timestamp": ts,
            "firmware": fw, "port": args.port, "seed": seed,
            "shielded_coil": args.shielded, "shield_method": args.shield_note,
            "lo_freq_hz": LO_FREQ, "hi_freq_hz": HI_FREQ,
            "lockin_freqs": LOCKIN_FREQS,
            "blocks_per_condition": BLOCKS_PER_CONDITION,
            "block_duration_s": BLOCK_DURATION, "settle_s": SETTLE_TIME,
        },
        "sealed_prediction": prediction,
        "schedule": [{"block": bi, "condition": s["condition"], "rep": s["rep"]}
                     for bi, s in enumerate(schedule)],
        "verdict": verdict,
        "blocks": all_blocks,
    }

    out = data_dir / "xor_shield_test_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 78)


if __name__ == "__main__":
    main()
