#!/usr/bin/env python3
"""phase_force_roundrobin_v1.py — PHASE-FORCING ROUND-ROBIN.

Forces each coil (weakest first) to negative then positive phase offsets
using the firmware O command, while the other two stay at offset 0.
Observes how the non-forced coils respond: do they follow, fight, or
stay out?

Round-robin order: weakest → strongest (c2, c1, c0 based on run 3 state).
For each target coil, sweeps offsets negative-first then positive.

Drive: single-tone 18 Hz (transition zone, known coupling frequency).
Lock-in at 18 Hz on all 3 channels.

Usage:
  python phase_force_roundrobin_v1.py --port COM10 [--duration 10] [--reps 3]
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


DRIVE_FREQ = 18  # Hz, single-tone in the transition zone

# Offsets to test per target coil: negative first, then positive
OFFSETS = [-180, -135, -90, -45, 45, 90, 135, 180]

# Round-robin order: weakest → strongest (from run 3 state)
TARGET_ORDER = [2, 1, 0]  # c2 (dead), c1 (weak), c0 (dominant)

BASE_SEQ = [
    ("x",       0.5),
    ("TD 100",  0.2),
    ("TM 0",    0.2),   # single-tone
    ("M 3",     0.2),
    ("K 0",     0.2),
]


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def configure_drive(ser, target_ch, offset_deg):
    """Set up single-tone drive at DRIVE_FREQ with one coil offset-forced."""
    for c, w in BASE_SEQ:
        cmd(ser, c, w)
    # Set offsets: target channel gets the offset, others get 0
    for ch in range(3):
        if ch == target_ch:
            cmd(ser, f"O {ch} {offset_deg}", 0.2)
        else:
            cmd(ser, f"O {ch} 0", 0.2)
    cmd(ser, f"T {DRIVE_FREQ}", 0.2)
    cmd(ser, f"L {DRIVE_FREQ}", 0.8)
    # Wait for header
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
        description="Phase-forcing round-robin: offset each coil, watch the others")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=10,
                    help="Seconds per rep")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"phase_force_rr_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    n_conditions = 1 + len(TARGET_ORDER) * len(OFFSETS)  # baseline + round-robin
    total = n_conditions * args.reps * (args.duration + 5)

    print()
    print("=" * 70)
    print("  PHASE-FORCING ROUND-ROBIN v1")
    print(f"  Drive: single-tone {DRIVE_FREQ} Hz")
    print(f"  Target order: c{TARGET_ORDER[0]} → c{TARGET_ORDER[1]}"
          f" → c{TARGET_ORDER[2]} (weakest → strongest)")
    print(f"  Offsets: {OFFSETS}")
    print("=" * 70)
    print(f"  Conditions: {n_conditions} (1 baseline +"
          f" {len(TARGET_ORDER)}×{len(OFFSETS)} forced)")
    print(f"  Duration: {args.duration}s × {args.reps} reps per condition")
    print(f"  Est. time: {total:.0f}s ({total/60:.1f} min)")
    print(f"  Output: {data_dir}")
    print("=" * 70)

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

    # === BASELINE (all offsets 0) ===
    print(f"\n  === BASELINE: all offsets 0, {DRIVE_FREQ} Hz ===")
    baseline_key = "baseline"
    all_data[baseline_key] = {"reps": [], "target": None, "offset": 0}

    for rep in range(args.reps):
        configure_drive(ser, 0, 0)  # all 0 (configure_drive sets others to 0)
        # But explicitly set all to 0
        for ch in range(3):
            cmd(ser, f"O {ch} 0", 0.2)
        time.sleep(2.0)

        print(f"    Rep {rep+1}/{args.reps}...", end="", flush=True)
        samples = collect_streaming(ser, args.duration)

        rep_result = {"n": len(samples)}
        for ci in range(3):
            amp, phi, n = lockin(samples, DRIVE_FREQ, ci)
            rep_result[f"c{ci}"] = {"amp": round(amp, 2), "phi": round(phi, 2)}

        all_data[baseline_key]["reps"].append(rep_result)
        amps = [rep_result[f"c{ci}"]["amp"] for ci in range(3)]
        print(f" {len(samples)}  c0={amps[0]:7.0f}  c1={amps[1]:7.0f}"
              f"  c2={amps[2]:7.0f}")
        cmd(ser, "x", 0.5)
        time.sleep(0.5)

    # === ROUND-ROBIN ===
    for target_ch in TARGET_ORDER:
        print(f"\n  {'='*60}")
        print(f"  FORCING c{target_ch} (others at offset 0)")
        print(f"  {'='*60}")

        for offset in OFFSETS:
            cond_key = f"c{target_ch}_offset_{offset}"
            all_data[cond_key] = {
                "reps": [], "target": target_ch, "offset": offset}

            print(f"\n    --- c{target_ch} offset={offset:+d}° ---")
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
                # Mark which coils are "in" vs "out"
                max_amp = max(amps)
                threshold = max_amp * 0.1 if max_amp > 50 else 10
                in_coils = [i for i in range(3) if amps[i] > threshold]
                out_coils = [i for i in range(3) if amps[i] <= threshold]

                in_str = ",".join(f"c{i}" for i in in_coils) or "none"
                out_str = ",".join(f"c{i}" for i in out_coils) or "none"
                print(f" {len(samples)}  c0={amps[0]:7.0f}  c1={amps[1]:7.0f}"
                      f"  c2={amps[2]:7.0f}  IN=[{in_str}]"
                      f"  phi: {phis[0]:+6.1f} {phis[1]:+6.1f} {phis[2]:+6.1f}")

                cmd(ser, "x", 0.5)
                time.sleep(0.5)

    ser.close()

    # === SUMMARY TABLE ===
    print("\n" + "=" * 86)
    print("  PHASE-FORCING ROUND-ROBIN — SUMMARY")
    print("=" * 86)
    print(f"  {'condition':>22}  {'c0 amp':>10}  {'c1 amp':>10}"
          f"  {'c2 amp':>10}  {'c0 phi':>8}  {'c1 phi':>8}  {'c2 phi':>8}")
    print("  " + "-" * 82)

    summary = {}
    for cond_key, cond_data in all_data.items():
        reps = cond_data["reps"]
        s = {}
        for ci in range(3):
            amps = np.array([r[f"c{ci}"]["amp"] for r in reps])
            phis = np.array([r[f"c{ci}"]["phi"] for r in reps])
            phi_mean, phi_std, phi_R = circ_stats(phis)
            s[f"c{ci}"] = {
                "amp_mean": round(float(np.mean(amps)), 2),
                "amp_std": round(float(np.std(amps)), 2),
                "phi_mean": round(phi_mean, 2),
                "phi_std": round(phi_std, 2),
                "phi_R": round(phi_R, 4),
            }
        summary[cond_key] = s

        label = cond_key
        if cond_data["target"] is not None:
            label = f"c{cond_data['target']} @ {cond_data['offset']:+d}°"
        print(f"  {label:>22}  "
              f"{s['c0']['amp_mean']:8.1f}±{s['c0']['amp_std']:<4.0f}  "
              f"{s['c1']['amp_mean']:8.1f}±{s['c1']['amp_std']:<4.0f}  "
              f"{s['c2']['amp_mean']:8.1f}±{s['c2']['amp_std']:<4.0f}  "
              f"{s['c0']['phi_mean']:+7.1f}  "
              f"{s['c1']['phi_mean']:+7.1f}  "
              f"{s['c2']['phi_mean']:+7.1f}")

    # === PER-TARGET SUMMARY ===
    for target_ch in TARGET_ORDER:
        print(f"\n  c{target_ch} FORCED — response of other coils:")
        print(f"  {'offset':>8}  ", end="")
        others = [i for i in range(3) if i != target_ch]
        for oi in others:
            print(f"{'c'+str(oi)+' amp':>10}  {'c'+str(oi)+' phi':>8}  ", end="")
        print(f"{'c'+str(target_ch)+' amp':>12}")
        print("  " + "-" * 68)

        for offset in OFFSETS:
            cond_key = f"c{target_ch}_offset_{offset}"
            s = summary[cond_key]
            print(f"  {offset:+8d}  ", end="")
            for oi in others:
                print(f"{s[f'c{oi}']['amp_mean']:8.1f}±{s[f'c{oi}']['amp_std']:<3.0f}  "
                      f"{s[f'c{oi}']['phi_mean']:+7.1f}  ", end="")
            print(f"{s[f'c{target_ch}']['amp_mean']:10.1f}±"
                  f"{s[f'c{target_ch}']['amp_std']:<4.0f}")

    # Save
    save = {
        "manifest": {
            "script": "phase_force_roundrobin_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "drive_freq_hz": DRIVE_FREQ,
            "drive_mode": "single-tone TM 0, TD 100, M 3, K 0",
            "duration_s": args.duration,
            "n_reps": args.reps,
            "offsets_deg": OFFSETS,
            "target_order": TARGET_ORDER,
            "note": "Phase-forcing round-robin: offset each coil weakest-first, "
                    "watch how others respond. Brian DIRECT.",
        },
        "noise_baseline": noise,
        "summary": summary,
        "per_condition_per_rep": {k: v for k, v in all_data.items()},
    }

    out = data_dir / "phase_force_rr_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 86)


if __name__ == "__main__":
    main()
