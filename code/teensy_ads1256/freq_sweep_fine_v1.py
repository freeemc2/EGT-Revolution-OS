#!/usr/bin/env python3
"""freq_sweep_fine_v1.py — FINE FREQUENCY SWEEP 14-20 Hz, 0.5 Hz steps.

Zooms into the transition zone discovered in freq_sweep_v1.
Maps where the 2-in-1-out coupling engages with 0.5 Hz resolution.

Single-tone drive (TM 0) at each frequency. Lock-in at the drive
frequency. 5 reps per frequency to catch multiple phases of the
coil rotation (2-in-1-out pattern).

Usage:
  python freq_sweep_fine_v1.py --port COM10 [--duration 15] [--reps 5]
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


FREQS = [f / 10 for f in range(140, 205, 5)]  # 14.0, 14.5, 15.0, ... 20.0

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
        description="Fine frequency sweep 14-20 Hz, 0.5 Hz steps")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=15,
                    help="Seconds per rep per frequency")
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"freq_sweep_fine_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total = len(FREQS) * args.reps * (args.duration + 5)

    print()
    print("=" * 70)
    print("  FINE FREQUENCY SWEEP v1 — TRANSITION ZONE")
    print("  Single-tone drive, 0.5 Hz steps, 2-in-1-out mapping")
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

            rep_result = {"n": len(samples)}
            for ci in range(3):
                amp, phi, n = lockin(samples, freq, ci)
                rep_result[f"c{ci}"] = {"amp": round(amp, 2), "phi": round(phi, 2)}
            all_data[freq].append(rep_result)

            # Identify OUT coil
            amps = [rep_result[f"c{ci}"]["amp"] for ci in range(3)]
            out_idx = amps.index(min(amps))
            in_pair = [i for i in range(3) if i != out_idx]
            in_amps = [amps[i] for i in in_pair]
            ratio = max(in_amps) / min(in_amps) if min(in_amps) > 0.1 else 0

            print(f" {len(samples)}  c0={amps[0]:7.0f}  c1={amps[1]:7.0f}"
                  f"  c2={amps[2]:7.0f}  OUT=c{out_idx}"
                  f"  in-ratio={ratio:.2f}")

            cmd(ser, "x", 0.5)
            time.sleep(0.5)

    ser.close()

    # === SUMMARY ===
    print("\n" + "=" * 70)
    print("  TRANSITION ZONE — ALL THREE CHANNELS")
    print("=" * 70)
    print(f"  {'Hz':>5}  {'c0 amp':>10}  {'c1 amp':>10}  {'c2 amp':>10}"
          f"  {'OUT pattern':>14}")
    print("  " + "-" * 60)

    summary = {}
    for freq in FREQS:
        reps = all_data[freq]
        s = {}
        out_counts = [0, 0, 0]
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

        # Count which coil is OUT per rep
        for r in reps:
            amps_r = [r[f"c{ci}"]["amp"] for ci in range(3)]
            out_idx = amps_r.index(min(amps_r))
            out_counts[out_idx] += 1
        s["out_pattern"] = {f"c{i}": out_counts[i] for i in range(3)}
        summary[freq] = s

        out_str = " ".join(f"c{i}:{out_counts[i]}" for i in range(3)
                           if out_counts[i] > 0)
        print(f"  {freq:5.1f}  {s['c0']['amp_mean']:8.1f}±{s['c0']['amp_std']:<4.0f}"
              f"  {s['c1']['amp_mean']:8.1f}±{s['c1']['amp_std']:<4.0f}"
              f"  {s['c2']['amp_mean']:8.1f}±{s['c2']['amp_std']:<4.0f}"
              f"  {out_str}")

    # Inter-channel phase spread per rep (when in transition)
    print(f"\n  PHASE LOCK (spread between channels, per rep):")
    print(f"  {'Hz':>5}  {'rep1':>8}  {'rep2':>8}  {'rep3':>8}  {'rep4':>8}  {'rep5':>8}")
    print("  " + "-" * 50)
    for freq in FREQS:
        reps = all_data[freq]
        spreads = []
        for r in reps:
            phis = [r[f"c{ci}"]["phi"] for ci in range(3)]
            # Circular spread: max angular distance between any pair
            rads = [np.deg2rad(p) for p in phis]
            max_spread = 0
            for i in range(3):
                for j in range(i+1, 3):
                    diff = abs(np.degrees(np.arctan2(
                        np.sin(rads[i] - rads[j]),
                        np.cos(rads[i] - rads[j]))))
                    max_spread = max(max_spread, diff)
            spreads.append(max_spread)
        spread_strs = [f"{sp:6.1f}°" for sp in spreads]
        print(f"  {freq:5.1f}  {'  '.join(spread_strs)}")

    # Save
    save = {
        "manifest": {
            "script": "freq_sweep_fine_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "duration_s": args.duration,
            "n_reps": args.reps,
            "freqs_hz": FREQS,
            "drive": "single-tone TM 0, TD 100, M 3, K 0",
            "note": "Fine sweep of transition zone 14-20 Hz",
        },
        "noise_baseline": noise,
        "summary": {str(f): v for f, v in summary.items()},
        "per_freq_per_rep": {str(f): v for f, v in all_data.items()},
    }

    out = data_dir / "freq_sweep_fine_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 70)


if __name__ == "__main__":
    main()
