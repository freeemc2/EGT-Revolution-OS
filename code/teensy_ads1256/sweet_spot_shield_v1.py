#!/usr/bin/env python3
"""sweet_spot_shield_v1.py — SIMPLE: sweet spot drive, all coils shielded+grounded.

Bench config (Brian sets physically):
  - c1 shielded with aluminum foil
  - All coils grounded
  - 14" separation
  - Non-symmetric configuration

Drive: single-tone sweet spot (L=16, TM 0, M=3, TD 100, K=0, offsets 0).
Protocol: alternating ON/OFF blocks, 60s each, 10s settle.
  6 ON + 6 OFF = 12 blocks, randomized.

Analysis: per-block broadband (lock-in 1-20 Hz), raw stats, spectral shape.
Decision: if c1/c2 broadband under drive >> drive-off → signal persists through shield.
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


DRIVE_FREQ = 16
LOCKIN_FREQS = list(range(1, 21))

BLOCKS_PER_CONDITION = 6
BLOCK_DURATION = 60
SETTLE_TIME = 10
WINDOW_S = 2.0
STEP_S = 1.0

CONDITIONS = {
    "A_drive_on": {"tm": 0, "m": 3, "freq": DRIVE_FREQ, "td": 100, "k": 0},
    "C_drive_off": None,
}


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def start_condition(ser, cond_key):
    cmd(ser, "x", 0.5)
    time.sleep(0.3)
    if cond_key == "C_drive_off":
        return
    cond = CONDITIONS[cond_key]
    cmd(ser, "x", 0.3)
    cmd(ser, f"TD {cond['td']}", 0.2)
    cmd(ser, f"TM {cond['tm']}", 0.2)
    cmd(ser, f"M {cond['m']}", 0.2)
    cmd(ser, f"K {cond['k']}", 0.2)
    cmd(ser, "O 0 0", 0.2)
    cmd(ser, "O 1 0", 0.2)
    cmd(ser, "O 2 0", 0.2)
    cmd(ser, f"L {cond['freq']}", 0.8)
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
    result = {"n_samples": len(samples)}
    for ci in range(3):
        vals = np.array([s["ch"][ci] for s in samples], dtype=np.float64)
        result[f"c{ci}_raw_mean"] = round(float(np.mean(vals)), 1)
        result[f"c{ci}_raw_std"] = round(float(np.std(vals)), 1)
        result[f"c{ci}_raw_min"] = round(float(np.min(vals)), 1)
        result[f"c{ci}_raw_max"] = round(float(np.max(vals)), 1)
        result[f"c{ci}_raw_median"] = round(float(np.median(vals)), 1)
    for freq_hz in LOCKIN_FREQS:
        for ci in range(3):
            amp, phi = fast_lockin(samples, freq_hz, ci)
            result[f"c{ci}_amp_{freq_hz}hz"] = round(amp, 2)
            result[f"c{ci}_phi_{freq_hz}hz"] = round(phi, 2)
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--bench-note", default="c1 aluminum shielded, all grounded, 14in separation, asymmetric config")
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
    data_dir = Path(__file__).parent / "data" / f"sweet_spot_shield_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total_blocks = len(schedule)
    total_time = total_blocks * (BLOCK_DURATION + SETTLE_TIME)

    print()
    print("=" * 70)
    print("  SWEET SPOT SHIELD TEST v1")
    print(f"  Bench: {args.bench_note}")
    print(f"  Drive: single-tone {DRIVE_FREQ} Hz, TM 0, M=3, TD 100")
    print(f"  Blocks: {BLOCKS_PER_CONDITION} ON + {BLOCKS_PER_CONDITION} OFF = {total_blocks}")
    print(f"  Each: {BLOCK_DURATION}s + {SETTLE_TIME}s settle")
    print(f"  Lock-in: {LOCKIN_FREQS[0]}-{LOCKIN_FREQS[-1]} Hz")
    print(f"  Seed: {seed}")
    print(f"  Total: {total_time}s ({total_time/60:.1f} min)")
    print(f"  Output: {data_dir}")
    print("=" * 70)

    if not args.no_prompt:
        input("\n  Confirm bench config, press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    all_blocks = []
    for bi, block in enumerate(schedule):
        cond = block["condition"]
        label = "DRIVE ON" if cond == "A_drive_on" else "DRIVE OFF"
        print(f"\n  Block {bi+1}/{total_blocks}: {label} (rep {block['rep']+1})")

        start_condition(ser, cond)
        time.sleep(2.0)
        samples = collect_samples(ser, BLOCK_DURATION)
        analysis = analyze_block(samples)
        cmd(ser, "x", 0.5)

        block_result = {"block_index": bi, "condition": cond, "rep": block["rep"]}
        block_result.update(analysis)
        all_blocks.append(block_result)

        print(f"    {analysis['n_samples']} samples")
        for ci in range(3):
            amp16 = analysis.get(f"c{ci}_amp_16hz", 0)
            std = analysis.get(f"c{ci}_raw_std", 0)
            bb = np.mean([analysis.get(f"c{ci}_amp_{f}hz", 0) for f in range(1, 11)])
            print(f"    c{ci}: 16Hz={amp16:.1f}, bb(1-10)={bb:.1f}, raw_std={std:.0f}")

        if bi < total_blocks - 1:
            print(f"    Settling {SETTLE_TIME}s...")
            time.sleep(SETTLE_TIME)

    ser.close()

    # === RESULTS ===
    print(f"\n" + "=" * 70)
    print("  RESULTS — SWEET SPOT SHIELD TEST")
    print("=" * 70)

    for cond_key in ["C_drive_off", "A_drive_on"]:
        blocks = [b for b in all_blocks if b["condition"] == cond_key]
        label = "DRIVE ON" if cond_key == "A_drive_on" else "DRIVE OFF"
        print(f"\n  {label} ({len(blocks)} blocks of {BLOCK_DURATION}s):")

        for ci in range(3):
            stds = [b[f"c{ci}_raw_std"] for b in blocks]
            amp16s = [b[f"c{ci}_amp_16hz"] for b in blocks]
            bbs = [np.mean([b[f"c{ci}_amp_{f}hz"] for f in range(1, 11)]) for b in blocks]

            print(f"\n    c{ci}:")
            print(f"      raw_std:  mean={np.mean(stds):.0f}, per-block={[round(s) for s in stds]}")
            print(f"      16Hz amp: mean={np.mean(amp16s):.1f}, per-block={[round(a,1) for a in amp16s]}")
            print(f"      bb(1-10): mean={np.mean(bbs):.1f}, per-block={[round(b,1) for b in bbs]}")

            print(f"      spectrum: ", end="")
            for freq_hz in LOCKIN_FREQS:
                amps = [b[f"c{ci}_amp_{freq_hz}hz"] for b in blocks]
                print(f"{freq_hz}Hz={np.mean(amps):.0f} ", end="")
            print()

    # === VERDICT ===
    print(f"\n" + "=" * 70)
    print("  VERDICT")
    print("=" * 70)

    on_blocks = [b for b in all_blocks if b["condition"] == "A_drive_on"]
    off_blocks = [b for b in all_blocks if b["condition"] == "C_drive_off"]

    for ci in range(3):
        on_std = np.mean([b[f"c{ci}_raw_std"] for b in on_blocks])
        off_std = np.mean([b[f"c{ci}_raw_std"] for b in off_blocks])
        on_16 = np.mean([b[f"c{ci}_amp_16hz"] for b in on_blocks])
        off_16 = np.mean([b[f"c{ci}_amp_16hz"] for b in off_blocks])
        on_bb = np.mean([np.mean([b[f"c{ci}_amp_{f}hz"] for f in range(1, 11)]) for b in on_blocks])
        off_bb = np.mean([np.mean([b[f"c{ci}_amp_{f}hz"] for f in range(1, 11)]) for b in off_blocks])

        std_ratio = on_std / off_std if off_std > 0 else 0
        amp16_ratio = on_16 / off_16 if off_16 > 0 else 0
        bb_ratio = on_bb / off_bb if off_bb > 0 else 0

        print(f"\n  c{ci}:")
        print(f"    raw_std:  ON={on_std:.0f} / OFF={off_std:.0f} = {std_ratio:.2f}x")
        print(f"    16Hz:     ON={on_16:.1f} / OFF={off_16:.1f} = {amp16_ratio:.2f}x")
        print(f"    bb(1-10): ON={on_bb:.1f} / OFF={off_bb:.1f} = {bb_ratio:.2f}x")

        if std_ratio > 2:
            print(f"    >>> SIGNAL DETECTED through shield ({std_ratio:.1f}x)")
        elif std_ratio > 1.3:
            print(f"    >>> MARGINAL ({std_ratio:.2f}x)")
        else:
            print(f"    >>> NO SIGNAL ({std_ratio:.2f}x)")

    print(f"\n" + "=" * 70)

    save = {
        "manifest": {
            "script": "sweet_spot_shield_v1.py", "version": "1.0", "timestamp": ts,
            "firmware": fw, "port": args.port, "seed": seed,
            "bench_note": args.bench_note,
            "drive_freq_hz": DRIVE_FREQ, "drive_mode": "single-tone TM 0",
            "drive_params": "M=3, TD=100, K=0, offsets=0",
            "lockin_freqs": LOCKIN_FREQS,
            "blocks_per_condition": BLOCKS_PER_CONDITION,
            "block_duration_s": BLOCK_DURATION, "settle_s": SETTLE_TIME,
        },
        "schedule": [{"block": bi, "condition": s["condition"], "rep": s["rep"]}
                     for bi, s in enumerate(schedule)],
        "blocks": all_blocks,
    }

    out = data_dir / "sweet_spot_shield_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 70)


if __name__ == "__main__":
    main()
