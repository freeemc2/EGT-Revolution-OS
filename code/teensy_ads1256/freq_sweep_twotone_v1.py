#!/usr/bin/env python3
"""freq_sweep_twotone_v1.py — TWO-TONE (XOR) FREQUENCY SWEEP.

Same transition zone as the single-tone fine sweeps, but with XOR drive
(TM 1). Sweeps the LOW frequency (L) while holding HIGH fixed at 20 Hz,
so XOR difference = 20-L and XOR sum = 20+L.

Lock-in at both the difference freq (20-L) and the sum freq (20+L),
plus the fundamentals L and 20 Hz as null checks.

Tests whether two-tone forcing pulls all three coils in where
single-tone could only hold 2-in-1-out.

Usage:
  python freq_sweep_twotone_v1.py --port COM10 [--duration 10] [--reps 5]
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


# Sweep L from 1-19 Hz with T fixed at 20 Hz
# XOR diff = 20-L, XOR sum = 20+L
# Keep L < T (required for XOR)
LO_FREQS = list(range(1, 20))  # 1-19 Hz
HI_FREQ = 20  # fixed

BASE_SEQ = [
    ("x",       0.5),
    ("O 0 0",   0.2),
    ("O 1 0",   0.2),
    ("O 2 0",   0.2),
    ("TD 100",  0.2),
    ("TM 1",    0.2),
    ("M 3",     0.2),
    ("K 0",     0.2),
]


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def configure_xor_drive(ser, lo_freq, hi_freq):
    for c, w in BASE_SEQ:
        cmd(ser, c, w)
    cmd(ser, f"T {hi_freq}", 0.2)
    cmd(ser, f"L {lo_freq}", 0.8)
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
        description="Two-tone (XOR) frequency sweep, L variable, T=20 Hz fixed")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=10,
                    help="Seconds per rep")
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"freq_sweep_twotone_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total = len(LO_FREQS) * args.reps * (args.duration + 5)

    print()
    print("=" * 70)
    print("  TWO-TONE (XOR) FREQUENCY SWEEP v1")
    print("  XOR drive: L variable, T=20 Hz fixed")
    print("  Lock-in at diff (20-L) and sum (20+L)")
    print("=" * 70)
    print(f"  L frequencies: {LO_FREQS[0]}-{LO_FREQS[-1]} Hz"
          f" ({len(LO_FREQS)} steps), T={HI_FREQ} Hz")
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
    print(f"    {len(noise_samples)} samples")
    for ci in range(3):
        print(f"    c{ci}: std={noise[f'c{ci}']['std']:.0f}")

    all_data = {}

    for lo in LO_FREQS:
        diff_f = HI_FREQ - lo
        sum_f = HI_FREQ + lo
        analysis_freqs = [diff_f, sum_f, lo, HI_FREQ]
        # Filter: only analyze freqs <= 24 Hz (result gate)
        analysis_freqs = [f for f in analysis_freqs if f <= 24]

        print(f"\n  === L={lo} Hz, T={HI_FREQ} Hz === "
              f"(diff={diff_f}, sum={sum_f})")
        all_data[lo] = {"reps": [], "analysis_freqs": analysis_freqs,
                        "diff_f": diff_f, "sum_f": sum_f}

        for rep in range(args.reps):
            configure_xor_drive(ser, lo, HI_FREQ)
            settle = max(2.0, 2.0 / lo)
            time.sleep(settle)

            print(f"    Rep {rep+1}/{args.reps}...", end="", flush=True)
            samples = collect_streaming(ser, args.duration)

            rep_result = {"n": len(samples)}
            for ci in range(3):
                rep_result[f"c{ci}"] = {}
                for af in analysis_freqs:
                    amp, phi, n = lockin(samples, af, ci)
                    rep_result[f"c{ci}"][f"{af}hz"] = {
                        "amp": round(amp, 2), "phi": round(phi, 2)}

            all_data[lo]["reps"].append(rep_result)

            # Print diff-freq amplitudes and OUT coil
            diff_amps = [rep_result[f"c{ci}"][f"{diff_f}hz"]["amp"]
                         for ci in range(3)]
            out_idx = diff_amps.index(min(diff_amps))
            print(f" {len(samples)}  "
                  f"c0={diff_amps[0]:7.0f}  c1={diff_amps[1]:7.0f}"
                  f"  c2={diff_amps[2]:7.0f}  OUT=c{out_idx}"
                  f"  @{diff_f}Hz(diff)")

            cmd(ser, "x", 0.5)
            time.sleep(0.5)

    ser.close()

    # === SUMMARY ===
    print("\n" + "=" * 78)
    print("  TWO-TONE RESPONSE — DIFF FREQUENCY (20-L)")
    print("=" * 78)
    print(f"  {'L':>3}  {'diff':>4}  {'c0 amp':>10}  {'c1 amp':>10}"
          f"  {'c2 amp':>10}  {'OUT':>12}  {'phase spread':>14}")
    print("  " + "-" * 72)

    summary = {}
    for lo in LO_FREQS:
        d = all_data[lo]
        diff_f = d["diff_f"]
        reps = d["reps"]
        s = {}
        out_counts = [0, 0, 0]

        for ci in range(3):
            amps = np.array([r[f"c{ci}"][f"{diff_f}hz"]["amp"]
                             for r in reps])
            phis = np.array([r[f"c{ci}"][f"{diff_f}hz"]["phi"]
                             for r in reps])
            phi_mean, phi_std, phi_R = circ_stats(phis)
            s[f"c{ci}"] = {
                "diff_amp_mean": round(float(np.mean(amps)), 2),
                "diff_amp_std": round(float(np.std(amps)), 2),
                "diff_phi_mean": round(phi_mean, 2),
                "diff_phi_std": round(phi_std, 2),
                "diff_phi_R": round(phi_R, 4),
            }

        # OUT pattern and phase spread per rep
        spreads = []
        for r in reps:
            da = [r[f"c{ci}"][f"{diff_f}hz"]["amp"] for ci in range(3)]
            out_idx = da.index(min(da))
            out_counts[out_idx] += 1
            phis = [r[f"c{ci}"][f"{diff_f}hz"]["phi"] for ci in range(3)]
            rads = [np.deg2rad(p) for p in phis]
            max_sp = 0
            for i in range(3):
                for j in range(i+1, 3):
                    diff = abs(np.degrees(np.arctan2(
                        np.sin(rads[i] - rads[j]),
                        np.cos(rads[i] - rads[j]))))
                    max_sp = max(max_sp, diff)
            spreads.append(max_sp)

        s["out_pattern"] = {f"c{i}": out_counts[i] for i in range(3)}
        s["phase_spreads"] = [round(sp, 1) for sp in spreads]
        summary[lo] = s

        out_str = " ".join(f"c{i}:{out_counts[i]}" for i in range(3)
                           if out_counts[i] > 0)
        avg_spread = np.mean(spreads)
        print(f"  {lo:3d}  {diff_f:4d}  "
              f"{s['c0']['diff_amp_mean']:8.1f}±{s['c0']['diff_amp_std']:<4.0f}  "
              f"{s['c1']['diff_amp_mean']:8.1f}±{s['c1']['diff_amp_std']:<4.0f}  "
              f"{s['c2']['diff_amp_mean']:8.1f}±{s['c2']['diff_amp_std']:<4.0f}  "
              f"{out_str:>12}  {avg_spread:6.1f}°")

    # Save
    save = {
        "manifest": {
            "script": "freq_sweep_twotone_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "duration_s": args.duration,
            "n_reps": args.reps,
            "lo_freqs_hz": LO_FREQS,
            "hi_freq_hz": HI_FREQ,
            "drive": "XOR TM 1, TD 100, M 3, K 0, T=20 fixed",
        },
        "noise_baseline": noise,
        "summary": {str(lo): v for lo, v in summary.items()},
        "per_lo_per_rep": {str(lo): v for lo, v in all_data.items()},
    }

    out = data_dir / "freq_sweep_twotone_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 78)


if __name__ == "__main__":
    main()
