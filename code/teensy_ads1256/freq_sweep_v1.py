#!/usr/bin/env python3
"""freq_sweep_v1.py — SINGLE-TONE FREQUENCY SWEEP 1-20 Hz.

Maps the coil coupling response (lock-in amplitude and phase) as a
function of drive frequency across the full allowed band (≤20 Hz).

Single-tone drive (TM 0) at each frequency. Lock-in at the drive
frequency extracts the coherent response. Multiple reps per frequency
for statistics.

Usage:
  python freq_sweep_v1.py --port COM10 [--duration 15] [--reps 3]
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


FREQS = list(range(1, 21))  # 1-20 Hz inclusive

BASE_SEQ = [
    ("x",       0.5),
    ("O 0 0",   0.2),
    ("O 1 0",   0.2),
    ("O 2 0",   0.2),
    ("TD 100",  0.2),
    ("TM 0",    0.2),
    ("M 3",     0.2),
    ("K 0",     0.2),
]


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def configure_single_tone(ser, freq_hz):
    """Single-tone drive at freq_hz."""
    for c, w in BASE_SEQ:
        cmd(ser, c, w)
    cmd(ser, f"T {freq_hz}", 0.2)
    cmd(ser, f"L {freq_hz}", 0.8)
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
        description="Single-tone frequency sweep 1-20 Hz")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=15,
                    help="Seconds per rep per frequency")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"freq_sweep_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total = len(FREQS) * args.reps * (args.duration + 5)

    print()
    print("=" * 70)
    print("  FREQUENCY SWEEP v1")
    print("  Single-tone drive, lock-in at drive frequency")
    print("=" * 70)
    print(f"  Frequencies: {FREQS[0]}-{FREQS[-1]} Hz ({len(FREQS)} steps)")
    print(f"  Duration: {args.duration}s × {args.reps} reps per freq")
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
        for f in FREQS:
            amp, _, _ = lockin(noise_samples, f, ci)
            noise[f"c{ci}"][f"{f}hz"] = round(amp, 2)
    print(f"    {len(noise_samples)} samples")
    for ci in range(3):
        print(f"    c{ci}: std={noise[f'c{ci}']['std']:.0f}")

    all_data = {f: [] for f in FREQS}

    for freq in FREQS:
        print(f"\n  === {freq} Hz ===")
        for rep in range(args.reps):
            configure_single_tone(ser, freq)
            settle = max(2.0, 2.0 / freq)
            time.sleep(settle)

            print(f"    Rep {rep+1}/{args.reps}...", end="", flush=True)
            samples = collect_streaming(ser, args.duration)
            print(f" {len(samples)} samples", end="")

            rep_result = {"n": len(samples)}
            for ci in range(3):
                amp, phi, n = lockin(samples, freq, ci)
                rep_result[f"c{ci}"] = {"amp": round(amp, 2), "phi": round(phi, 2)}
            all_data[freq].append(rep_result)

            print(f"  c1={rep_result['c1']['amp']:.1f}")

            cmd(ser, "x", 0.5)
            time.sleep(0.5)

    ser.close()

    # === SUMMARY ===
    print("\n" + "=" * 70)
    print("  FREQUENCY RESPONSE CURVE")
    print("=" * 70)
    print(f"  {'Hz':>4}  {'c0 amp':>10}  {'c1 amp':>10}  {'c1 SNR':>8}"
          f"  {'c1 phi':>10}  {'c1 R':>6}  {'c2 amp':>10}")
    print("  " + "-" * 70)

    summary = {}
    for freq in FREQS:
        reps = all_data[freq]
        s = {}
        for ci in range(3):
            amps = np.array([r[f"c{ci}"]["amp"] for r in reps])
            phis = np.array([r[f"c{ci}"]["phi"] for r in reps])
            phi_mean, phi_std, phi_R = circ_stats(phis)
            noise_amp = noise[f"c{ci}"].get(f"{freq}hz", 1.0)
            snr = float(np.mean(amps) / noise_amp) if noise_amp > 0.1 else 0
            s[f"c{ci}"] = {
                "amp_mean": round(float(np.mean(amps)), 2),
                "amp_std": round(float(np.std(amps)), 2),
                "phi_mean": round(phi_mean, 2),
                "phi_std": round(phi_std, 2),
                "phi_R": round(phi_R, 4),
                "noise_amp": round(noise_amp, 2),
                "snr": round(snr, 1),
            }
        summary[freq] = s

        c1 = s["c1"]
        print(f"  {freq:4d}  {s['c0']['amp_mean']:8.1f}±{s['c0']['amp_std']:<4.0f}"
              f"  {c1['amp_mean']:8.1f}±{c1['amp_std']:<4.0f}"
              f"  {c1['snr']:6.1f}×"
              f"  {c1['phi_mean']:7.1f}°±{c1['phi_std']:<4.0f}"
              f"  {c1['phi_R']:.3f}"
              f"  {s['c2']['amp_mean']:8.1f}±{s['c2']['amp_std']:<4.0f}")

    # Find peak
    c1_amps = [(f, summary[f]["c1"]["amp_mean"]) for f in FREQS]
    peak_f, peak_a = max(c1_amps, key=lambda x: x[1])
    c1_snrs = [(f, summary[f]["c1"]["snr"]) for f in FREQS]
    peak_snr_f, peak_snr = max(c1_snrs, key=lambda x: x[1])

    print(f"\n  Peak c1 amplitude: {peak_a:.1f} counts at {peak_f} Hz")
    print(f"  Peak c1 SNR: {peak_snr:.1f}× at {peak_snr_f} Hz")

    # Save
    save = {
        "manifest": {
            "script": "freq_sweep_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "duration_s": args.duration,
            "n_reps": args.reps,
            "freqs_hz": FREQS,
            "drive": "single-tone TM 0, TD 100, M 3, K 0",
        },
        "noise_baseline": noise,
        "summary": {str(f): v for f, v in summary.items()},
        "per_freq_per_rep": {str(f): v for f, v in all_data.items()},
    }

    out = data_dir / "freq_sweep_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 70)


if __name__ == "__main__":
    main()
