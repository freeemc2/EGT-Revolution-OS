#!/usr/bin/env python3
"""mesh_state_lockin_v1.py — SWEET SPOT LOCK-IN: MESH STATE COMPARISON.

Measures lock-in amplitude and phase at the sweet spot XOR drive frequencies
under labelled conditions (mesh_full, mesh_reduced, mesh_off, etc.).

XOR drive (L 5, T 15, TM 1) creates energy at:
  - 10 Hz (difference: 15-5)  — primary observable
  - 20 Hz (sum: 15+5)         — secondary observable
  - NOT at 5 Hz or 15 Hz (XOR cancels fundamentals) — null check

Protocol:
  1. Drive-OFF noise baseline (5s)
  2. Sweet spot XOR drive, N reps × D seconds
  3. Lock-in at 10, 20, 5, 15 Hz per coil per rep

Run under different mesh conditions and compare the saved JSON files.

Usage:
  python mesh_state_lockin_v1.py --port COM10 --condition mesh_full
  python mesh_state_lockin_v1.py --port COM10 --condition mesh_reduced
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


SWEET_SPOT_SEQ = [
    ("x",       0.5),
    ("O 0 0",   0.2),
    ("O 1 0",   0.2),
    ("O 2 0",   0.2),
    ("TD 100",  0.2),
    ("T 15",    0.2),
    ("TM 1",    0.2),
    ("M 3",     0.2),
    ("K 0",     0.2),
]

ANALYSIS_FREQS = [10, 20, 5, 15]


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def configure_xor_drive(ser):
    """Sweet spot XOR drive: L 5, T 15, TM 1."""
    for c, w in SWEET_SPOT_SEQ:
        cmd(ser, c, w)
    cmd(ser, "L 5", 0.8)
    deadline = time.time() + 2.0
    while time.time() < deadline:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"hdr"'):
                break
        time.sleep(0.01)


def collect_streaming(ser, duration_s):
    """Stream ADC data with firmware timestamps."""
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


def lockin_at_freq(samples, freq_hz, channel):
    """Lock-in using firmware microsecond timestamps as time reference.

    Returns (amplitude, phase_deg, n_samples).
    """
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
    phi_deg = np.degrees(np.arctan2(Q, I))

    return float(amp), float(phi_deg), len(vals)


def circ_stats(phis_deg):
    """Circular mean and std for phase angles in degrees."""
    rad = np.deg2rad(phis_deg)
    ms = np.mean(np.sin(rad))
    mc = np.mean(np.cos(rad))
    mean_deg = np.rad2deg(np.arctan2(ms, mc))
    R = np.sqrt(ms**2 + mc**2)
    std_deg = np.rad2deg(np.sqrt(-2 * np.log(R))) if R > 0.001 else 180.0
    return float(mean_deg), float(std_deg), float(R)


def run_noise_baseline(ser, duration_s=5):
    """Drive-OFF noise baseline: lock-in at all analysis freqs."""
    print(f"\n  NOISE BASELINE (drive OFF, {duration_s}s)...")
    cmd(ser, "x", 0.5)
    time.sleep(1)
    samples = collect_streaming(ser, duration_s)
    print(f"    {len(samples)} samples")

    noise = {}
    for ci in range(3):
        noise[f"c{ci}"] = {}
        vals = np.array([s["ch"][ci] for s in samples], dtype=np.float64)
        noise[f"c{ci}"]["raw_std"] = round(float(np.std(vals)), 1)
        noise[f"c{ci}"]["raw_pp"] = round(float(np.ptp(vals)), 0)
        for f in ANALYSIS_FREQS:
            amp, phi, n = lockin_at_freq(samples, f, ci)
            noise[f"c{ci}"][f"{f}hz"] = {"amp": round(amp, 2), "phi": round(phi, 2)}

    for ci in range(3):
        n = noise[f"c{ci}"]
        print(f"    c{ci}: std={n['raw_std']:.0f}, pp={n['raw_pp']:.0f}")
        for f in ANALYSIS_FREQS:
            print(f"      {f:2d} Hz noise: amp={n[f'{f}hz']['amp']:.1f}")

    return noise


def main():
    ap = argparse.ArgumentParser(
        description="Sweet spot XOR lock-in under labelled mesh conditions")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=30,
                    help="Seconds per rep")
    ap.add_argument("--reps", type=int, default=10,
                    help="Number of repetitions")
    ap.add_argument("--condition", required=True,
                    help="Label for this run (mesh_full, mesh_reduced, etc.)")
    ap.add_argument("--note", default="",
                    help="Free-text note about the mesh state")
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"mesh_state_v1_{args.condition}_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total_time_s = args.reps * (args.duration + 6) + 15

    print()
    print("=" * 70)
    print("  MESH STATE LOCK-IN v1")
    print("  Sweet spot XOR drive → lock-in at 10/20 Hz")
    print("=" * 70)
    print(f"  Condition: {args.condition}")
    if args.note:
        print(f"  Note: {args.note}")
    print(f"  Duration: {args.duration}s × {args.reps} reps")
    print(f"  Drive: L 5, T 15, TM 1 (XOR sweet spot)")
    print(f"  Signal freqs: 10 Hz (diff), 20 Hz (sum)")
    print(f"  Null freqs: 5 Hz, 15 Hz (XOR cancels)")
    print(f"  Est. time: {total_time_s:.0f}s")
    print(f"  Output: {data_dir}")
    print("=" * 70)

    if not args.no_prompt:
        input("\n  Press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    # === NOISE BASELINE ===
    noise = run_noise_baseline(ser, 5)

    # === MEASUREMENT REPS ===
    all_reps = []

    for rep in range(args.reps):
        configure_xor_drive(ser)
        time.sleep(3)

        print(f"\n  Rep {rep+1}/{args.reps}...", end="", flush=True)
        samples = collect_streaming(ser, args.duration)
        print(f" {len(samples)} samples")

        rep_data = {"n_samples": len(samples)}
        for ci in range(3):
            rep_data[f"c{ci}"] = {}
            for f in ANALYSIS_FREQS:
                amp, phi, n = lockin_at_freq(samples, f, ci)
                rep_data[f"c{ci}"][f"{f}hz"] = {
                    "amp": round(amp, 2),
                    "phi": round(phi, 2),
                    "n": n,
                }

        all_reps.append(rep_data)

        # Print per-rep summary
        for f in ANALYSIS_FREQS:
            tag = "SIG" if f in [10, 20] else "nul"
            amps = [rep_data[f"c{ci}"][f"{f}hz"]["amp"] for ci in range(3)]
            print(f"    {f:2d} Hz [{tag}]: "
                  f"c0={amps[0]:7.1f}  c1={amps[1]:7.1f}  c2={amps[2]:7.1f}")

        # Save raw per-rep data
        with open(data_dir / f"raw_rep{rep}.json", "w") as fh:
            json.dump(samples, fh, default=str)

        cmd(ser, "x", 0.5)
        time.sleep(1)

    ser.close()

    # === SUMMARY ===
    print("\n" + "=" * 70)
    print(f"  SUMMARY — condition: {args.condition}")
    print("=" * 70)

    stats = {}
    for f in ANALYSIS_FREQS:
        is_signal = f in [10, 20]
        label = "SIGNAL" if is_signal else "NULL"
        print(f"\n  {f} Hz ({label}):")
        for ci in range(3):
            amps = np.array([r[f"c{ci}"][f"{f}hz"]["amp"] for r in all_reps])
            phis = np.array([r[f"c{ci}"][f"{f}hz"]["phi"] for r in all_reps])
            phi_mean, phi_std, phi_R = circ_stats(phis)

            noise_amp = noise[f"c{ci}"][f"{f}hz"]["amp"]
            snr = np.mean(amps) / noise_amp if noise_amp > 0 else float("inf")

            print(f"    c{ci}: amp = {np.mean(amps):7.1f} ± {np.std(amps):5.1f}"
                  f"  (noise: {noise_amp:.1f}, SNR: {snr:.1f}×)")
            print(f"          phi = {phi_mean:7.1f}° ± {phi_std:5.1f}°"
                  f"  (R={phi_R:.3f})")

            stats.setdefault(f"c{ci}", {})[f"{f}hz"] = {
                "amp_mean": round(float(np.mean(amps)), 2),
                "amp_std": round(float(np.std(amps)), 2),
                "amp_sem": round(float(np.std(amps) / np.sqrt(len(amps))), 2),
                "phi_mean": round(phi_mean, 2),
                "phi_std": round(phi_std, 2),
                "phi_R": round(phi_R, 4),
                "noise_amp": round(noise_amp, 2),
                "snr": round(snr, 2),
            }

    # Save
    save = {
        "manifest": {
            "script": "mesh_state_lockin_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "duration_s": args.duration,
            "n_reps": args.reps,
            "condition": args.condition,
            "note": args.note,
            "drive": "L 5, T 15, TM 1 (XOR sweet spot)",
            "analysis_freqs_hz": ANALYSIS_FREQS,
        },
        "noise_baseline": noise,
        "stats": stats,
        "per_rep": all_reps,
    }

    out = data_dir / "mesh_state_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 70)


if __name__ == "__main__":
    main()
