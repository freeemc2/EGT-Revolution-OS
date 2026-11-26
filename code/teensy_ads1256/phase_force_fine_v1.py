#!/usr/bin/env python3
"""phase_force_fine_v1.py — FINE OFFSET SWEEP AROUND -90°.

The round-robin found that c2 @ -90° and c1 @ -135° trigger all-three-in
events. This script maps the threshold precisely:
  - Sweeps c2 offset from -120° to -30° in 10° steps (10 values)
  - Sweeps c1 offset from -165° to -105° in 10° steps (7 values)
  - More reps (5) to catch the sporadic engagement events

Drive: single-tone 18 Hz (same as round-robin).

Usage:
  python phase_force_fine_v1.py --port COM10 [--duration 10] [--reps 5]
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


DRIVE_FREQ = 18

# Fine sweeps centered on the engagement zones found in round-robin
SWEEPS = [
    {"target": 2, "offsets": list(range(-120, -25, 10)),
     "label": "c2 fine (-120 to -30)"},
    {"target": 1, "offsets": list(range(-165, -100, 10)),
     "label": "c1 fine (-165 to -105)"},
]

BASE_SEQ = [
    ("x",       0.5),
    ("TD 100",  0.2),
    ("TM 0",    0.2),
    ("M 3",     0.2),
    ("K 0",     0.2),
]


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def configure_drive(ser, target_ch, offset_deg):
    for c, w in BASE_SEQ:
        cmd(ser, c, w)
    for ch in range(3):
        if ch == target_ch:
            cmd(ser, f"O {ch} {offset_deg}", 0.2)
        else:
            cmd(ser, f"O {ch} 0", 0.2)
    cmd(ser, f"T {DRIVE_FREQ}", 0.2)
    cmd(ser, f"L {DRIVE_FREQ}", 0.8)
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


def circ_stats(phis_deg):
    rad = np.deg2rad(phis_deg)
    ms = np.mean(np.sin(rad))
    mc = np.mean(np.cos(rad))
    mean_deg = np.rad2deg(np.arctan2(ms, mc))
    R = np.sqrt(ms**2 + mc**2)
    std_deg = np.rad2deg(np.sqrt(-2 * np.log(R))) if R > 0.001 else 180.0
    return float(mean_deg), float(std_deg), float(R)


def main():
    ap = argparse.ArgumentParser(
        description="Fine offset sweep around engagement zones (-90° c2, -135° c1)")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=10)
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"phase_force_fine_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    n_cond = 1 + sum(len(s["offsets"]) for s in SWEEPS)
    total = n_cond * args.reps * (args.duration + 5)

    print()
    print("=" * 74)
    print("  FINE OFFSET SWEEP v1 — ENGAGEMENT ZONE MAPPING")
    print(f"  Drive: single-tone {DRIVE_FREQ} Hz")
    for sw in SWEEPS:
        print(f"  c{sw['target']}: offsets {sw['offsets'][0]} to"
              f" {sw['offsets'][-1]}° ({len(sw['offsets'])} steps)")
    print("=" * 74)
    print(f"  Conditions: {n_cond} (1 baseline + {n_cond-1} forced)")
    print(f"  Duration: {args.duration}s × {args.reps} reps per condition")
    print(f"  Est. time: {total:.0f}s ({total/60:.1f} min)")
    print(f"  Output: {data_dir}")
    print("=" * 74)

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

    # Baseline
    print(f"\n  === BASELINE: all offsets 0, {DRIVE_FREQ} Hz ===")
    all_data["baseline"] = {"reps": [], "target": None, "offset": 0}
    for rep in range(args.reps):
        configure_drive(ser, 0, 0)
        for ch in range(3):
            cmd(ser, f"O {ch} 0", 0.2)
        time.sleep(2.0)
        print(f"    Rep {rep+1}/{args.reps}...", end="", flush=True)
        samples = collect_streaming(ser, args.duration)
        rep_result = {"n": len(samples)}
        for ci in range(3):
            amp, phi, n = lockin(samples, DRIVE_FREQ, ci)
            rep_result[f"c{ci}"] = {"amp": round(amp, 2), "phi": round(phi, 2)}
        all_data["baseline"]["reps"].append(rep_result)
        amps = [rep_result[f"c{ci}"]["amp"] for ci in range(3)]
        print(f" {len(samples)}  c0={amps[0]:7.0f}  c1={amps[1]:7.0f}"
              f"  c2={amps[2]:7.0f}")
        cmd(ser, "x", 0.5)
        time.sleep(0.5)

    # Sweep each target
    for sw in SWEEPS:
        target_ch = sw["target"]
        print(f"\n  {'='*60}")
        print(f"  {sw['label']}")
        print(f"  {'='*60}")

        for offset in sw["offsets"]:
            cond_key = f"c{target_ch}_offset_{offset}"
            all_data[cond_key] = {
                "reps": [], "target": target_ch, "offset": offset}

            print(f"\n    --- c{target_ch} offset={offset:+d}° ---")
            engaged_count = 0
            for rep in range(args.reps):
                configure_drive(ser, target_ch, offset)
                time.sleep(2.0)
                print(f"      Rep {rep+1}/{args.reps}...", end="", flush=True)
                samples = collect_streaming(ser, args.duration)

                rep_result = {"n": len(samples)}
                for ci in range(3):
                    amp, phi, n = lockin(samples, DRIVE_FREQ, ci)
                    rep_result[f"c{ci}"] = {
                        "amp": round(amp, 2), "phi": round(phi, 2)}
                all_data[cond_key]["reps"].append(rep_result)

                amps = [rep_result[f"c{ci}"]["amp"] for ci in range(3)]
                phis = [rep_result[f"c{ci}"]["phi"] for ci in range(3)]

                # Detect all-three-in: all channels > 50 counts
                all_in = all(a > 50 for a in amps)
                if all_in:
                    engaged_count += 1

                # Phase spread between c1 and c2
                c1c2_spread = abs(np.degrees(np.arctan2(
                    np.sin(np.deg2rad(phis[1]) - np.deg2rad(phis[2])),
                    np.cos(np.deg2rad(phis[1]) - np.deg2rad(phis[2])))))

                marker = " *** ALL IN ***" if all_in else ""
                print(f" {len(samples)}  c0={amps[0]:7.0f}  c1={amps[1]:7.0f}"
                      f"  c2={amps[2]:7.0f}"
                      f"  c1-c2={c1c2_spread:5.1f}°"
                      f"  phi: {phis[0]:+6.1f} {phis[1]:+6.1f} {phis[2]:+6.1f}"
                      f"{marker}")
                cmd(ser, "x", 0.5)
                time.sleep(0.5)

            print(f"    → Engaged: {engaged_count}/{args.reps}")

    ser.close()

    # === SUMMARY ===
    print("\n" + "=" * 86)
    print("  FINE OFFSET SWEEP — ENGAGEMENT MAP")
    print("=" * 86)

    for sw in SWEEPS:
        target_ch = sw["target"]
        print(f"\n  c{target_ch} FORCED — engagement rate and amplitudes:")
        print(f"  {'offset':>8}  {'engaged':>8}  {'c0 amp':>10}"
              f"  {'c1 amp':>10}  {'c2 amp':>10}  {'c1-c2 spread':>14}")
        print("  " + "-" * 72)

        for offset in sw["offsets"]:
            cond_key = f"c{target_ch}_offset_{offset}"
            reps = all_data[cond_key]["reps"]

            engaged = 0
            spreads = []
            for r in reps:
                a = [r[f"c{ci}"]["amp"] for ci in range(3)]
                if all(x > 50 for x in a):
                    engaged += 1
                p1 = np.deg2rad(r["c1"]["phi"])
                p2 = np.deg2rad(r["c2"]["phi"])
                sp = abs(np.degrees(np.arctan2(np.sin(p1-p2), np.cos(p1-p2))))
                spreads.append(sp)

            c0m = np.mean([r["c0"]["amp"] for r in reps])
            c0s = np.std([r["c0"]["amp"] for r in reps])
            c1m = np.mean([r["c1"]["amp"] for r in reps])
            c1s = np.std([r["c1"]["amp"] for r in reps])
            c2m = np.mean([r["c2"]["amp"] for r in reps])
            c2s = np.std([r["c2"]["amp"] for r in reps])
            avg_sp = np.mean(spreads)

            bar = "█" * engaged + "░" * (args.reps - engaged)
            print(f"  {offset:+8d}  {engaged}/{args.reps} {bar}"
                  f"  {c0m:7.0f}±{c0s:<4.0f}"
                  f"  {c1m:7.0f}±{c1s:<4.0f}"
                  f"  {c2m:7.0f}±{c2s:<4.0f}"
                  f"  {avg_sp:6.1f}°")

    # Save
    save = {
        "manifest": {
            "script": "phase_force_fine_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "drive_freq_hz": DRIVE_FREQ,
            "drive_mode": "single-tone TM 0, TD 100, M 3, K 0",
            "duration_s": args.duration,
            "n_reps": args.reps,
            "sweeps": [{"target": s["target"], "offsets": s["offsets"]}
                       for s in SWEEPS],
            "note": "Fine sweep around engagement zones. c2 around -90°, "
                    "c1 around -135°. 10° steps, 5 reps.",
        },
        "noise_baseline": noise,
        "per_condition_per_rep": {k: v for k, v in all_data.items()},
    }

    out = data_dir / "phase_force_fine_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 86)


if __name__ == "__main__":
    main()
