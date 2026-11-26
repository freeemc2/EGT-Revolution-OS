#!/usr/bin/env python3
"""coil_speed_fw_phase_v1.py — DRIVE-PHASE-REFERENCED LOCK-IN.

Uses the firmware's drive phase (emitted in each streaming sample as "ph")
to do lock-in in Python. This combines:
  - Streaming mode's proper ADC timing (serial bottleneck paces the reads)
  - The drive's own phase accumulator (no Python clock drift)

For group delay: measure at baseFreq=5 Hz, then baseFreq=15 Hz (single-tone).
  tau = -(phi_15 - phi_5) / (360° × 10 Hz)

Requires firmware with "ph" field in emit_round (teensy_ads1256.ino patch).

Usage:
  python coil_speed_fw_phase_v1.py --port COM10 [--duration 30] [--reps 5]
"""
import argparse, json, time, math, sys, os, statistics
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


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    resp = ser.read(ser.in_waiting or 1).decode(errors="replace").strip()
    return resp


def configure_drive(ser, base_freq, single_tone=True):
    """Single-tone drive at base_freq Hz."""
    for c, w in SWEET_SPOT_SEQ:
        cmd(ser, c, w)
    if single_tone:
        cmd(ser, "TM 0", 0.2)
    cmd(ser, f"L {base_freq}", 0.8)
    deadline = time.time() + 2.0
    while time.time() < deadline:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"hdr"'):
                break
        time.sleep(0.01)


def collect_streaming(ser, duration_s):
    """Collect ADC streaming data with firmware phase."""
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
                    d = json.loads(line)
                    if "ph" in d:
                        samples.append(d)
                except (json.JSONDecodeError, KeyError):
                    pass
        else:
            time.sleep(0.0003)
    ser.write(b"g\n")
    time.sleep(0.05)
    ser.read(ser.in_waiting)
    return samples


def fw_phase_lockin(samples, channel):
    """Lock-in using firmware drive phase as reference.

    The firmware's 'ph' field is the drive's base phase accumulator
    in radians, snapshotted right after the ADC reads.

    Returns (amplitude, phase_deg, n_samples).
    """
    if len(samples) < 100:
        return 0, 0, 0

    vals = np.array([s["ch"][channel] for s in samples], dtype=float)
    ph = np.array([s["ph"] for s in samples], dtype=float)

    cos_ref = np.cos(ph)
    sin_ref = np.sin(ph)

    I = 2 * np.mean(vals * cos_ref)
    Q = 2 * np.mean(vals * sin_ref)
    amp = np.sqrt(I**2 + Q**2)
    phi_deg = -np.degrees(np.arctan2(Q, I))

    return amp, phi_deg, len(vals)


def python_clock_lockin(samples, freq_hz, channel):
    """Lock-in using firmware timestamps (Python clock reference).

    For comparison with the fw-phase lock-in.
    """
    if len(samples) < 100:
        return 0, 0, 0

    vals = np.array([s["ch"][channel] for s in samples], dtype=float)
    t_us = np.array([s["t_us"] for s in samples], dtype=float)
    t_s = t_us / 1e6

    cos_ref = np.cos(2 * np.pi * freq_hz * t_s)
    sin_ref = np.sin(2 * np.pi * freq_hz * t_s)

    I = 2 * np.mean(vals * cos_ref)
    Q = 2 * np.mean(vals * sin_ref)
    amp = np.sqrt(I**2 + Q**2)
    phi_deg = -np.degrees(np.arctan2(Q, I))

    return amp, phi_deg, len(vals)


def analyze_one_freq(all_reps_data, freq_hz, label):
    """Analyze repeated measurements at one frequency."""
    print(f"\n  {label} ({freq_hz} Hz):")
    print(f"    Reps: {len(all_reps_data)}")

    fw_results = {f"c{ci}": [] for ci in range(3)}
    py_results = {f"c{ci}": [] for ci in range(3)}

    for rep_idx, samples in enumerate(all_reps_data):
        for ci in range(3):
            fw_amp, fw_phi, fw_n = fw_phase_lockin(samples, ci)
            py_amp, py_phi, py_n = python_clock_lockin(samples, freq_hz, ci)
            fw_results[f"c{ci}"].append({"amp": fw_amp, "phi": fw_phi, "n": fw_n})
            py_results[f"c{ci}"].append({"amp": py_amp, "phi": py_phi, "n": py_n})

    stats = {}
    for ci in range(3):
        key = f"c{ci}"
        fw_phis = np.array([r["phi"] for r in fw_results[key]])
        fw_amps = np.array([r["amp"] for r in fw_results[key]])
        py_phis = np.array([r["phi"] for r in py_results[key]])
        py_amps = np.array([r["amp"] for r in py_results[key]])

        # Circular stats for phase
        def circ_stats(phis_deg):
            rad = np.deg2rad(phis_deg)
            ms = np.mean(np.sin(rad))
            mc = np.mean(np.cos(rad))
            mean_deg = np.rad2deg(np.arctan2(ms, mc))
            R = np.sqrt(ms**2 + mc**2)
            std_deg = np.rad2deg(np.sqrt(-2 * np.log(R))) if R > 0.001 else 180.0
            return mean_deg, std_deg

        fw_mean, fw_std = circ_stats(fw_phis)
        py_mean, py_std = circ_stats(py_phis)

        fw_time_std_ms = fw_std / (360 * freq_hz) * 1000
        py_time_std_ms = py_std / (360 * freq_hz) * 1000
        fw_time_sem = fw_time_std_ms / np.sqrt(len(fw_phis))
        py_time_sem = py_time_std_ms / np.sqrt(len(py_phis))

        print(f"    c{ci}:")
        print(f"      FW-phase: phi={fw_mean:.2f}° ± {fw_std:.2f}°, "
              f"amp={np.mean(fw_amps):.1f} ± {np.std(fw_amps):.1f}")
        print(f"      Py-clock: phi={py_mean:.2f}° ± {py_std:.2f}°, "
              f"amp={np.mean(py_amps):.1f} ± {np.std(py_amps):.1f}")
        print(f"      Phase→time std: FW {fw_time_std_ms:.3f} ms, "
              f"Py {py_time_std_ms:.3f} ms")
        print(f"      Phase→time SEM: FW {fw_time_sem:.3f} ms, "
              f"Py {py_time_sem:.3f} ms")

        stats[key] = {
            "fw_phi_mean": round(fw_mean, 3),
            "fw_phi_std": round(fw_std, 3),
            "fw_amp_mean": round(float(np.mean(fw_amps)), 1),
            "py_phi_mean": round(py_mean, 3),
            "py_phi_std": round(py_std, 3),
            "py_amp_mean": round(float(np.mean(py_amps)), 1),
            "fw_time_std_ms": round(fw_time_std_ms, 4),
            "py_time_std_ms": round(py_time_std_ms, 4),
            "fw_time_sem_ms": round(fw_time_sem, 4),
            "py_time_sem_ms": round(py_time_sem, 4),
            "n_reps": len(fw_phis),
        }

    return stats


def compute_group_delay(stats_lo, stats_hi, f_lo, f_hi, ref_key):
    """Group delay from two frequencies, using either 'fw' or 'py' reference."""
    df = f_hi - f_lo
    gd = {}
    for ci in range(3):
        key = f"c{ci}"
        if key not in stats_lo or key not in stats_hi:
            continue
        phi_lo = stats_lo[key][f"{ref_key}_phi_mean"]
        phi_hi = stats_hi[key][f"{ref_key}_phi_mean"]
        dphi = phi_hi - phi_lo
        tau_ms = -dphi / (360.0 * df) * 1000

        sem_lo = stats_lo[key][f"{ref_key}_time_sem_ms"] * f_lo * 360
        sem_hi = stats_hi[key][f"{ref_key}_time_sem_ms"] * f_hi * 360
        dphi_sem = np.sqrt(sem_lo**2 + sem_hi**2)
        tau_sem_ms = dphi_sem / (360.0 * df) * 1000

        gd[key] = {
            "phi_lo": phi_lo, "phi_hi": phi_hi,
            "dphi": round(dphi, 3),
            "tau_ms": round(tau_ms, 3),
            "tau_sem_ms": round(tau_sem_ms, 3),
        }
    return gd


def main():
    ap = argparse.ArgumentParser(
        description="Drive-phase-referenced lock-in coil speed measurement")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=30,
                    help="Seconds per rep per frequency")
    ap.add_argument("--reps", type=int, default=5,
                    help="Repetitions per frequency")
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"fw_phase_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total_time_s = 2 * args.reps * (args.duration + 8)

    print()
    print("=" * 70)
    print("  DRIVE-PHASE-REFERENCED LOCK-IN v1")
    print("  Streaming ADC + firmware drive phase → Python lock-in")
    print("=" * 70)
    print(f"  Duration: {args.duration}s × {args.reps} reps × 2 frequencies")
    print(f"  Est. time: {total_time_s:.0f}s")
    print(f"  Frequencies: 5 Hz, 15 Hz (single-tone, TM 0)")
    print(f"  Output: {data_dir}")
    print("=" * 70)

    if not args.no_prompt:
        input("\n  Press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    # Check for 'ph' field
    configure_drive(ser, 5, single_tone=True)
    time.sleep(2)
    test_samples = collect_streaming(ser, 1.0)
    if not test_samples:
        print("\n  ERROR: No streaming data received!")
        print("  Did you flash the firmware with the 'ph' field patch?")
        cmd(ser, "x", 0.5)
        ser.close()
        return
    if "ph" not in test_samples[0]:
        print(f"\n  ERROR: 'ph' field not in streaming data!")
        print(f"  Sample: {json.dumps(test_samples[0])}")
        print("  Flash the firmware with the drive-phase patch first.")
        cmd(ser, "x", 0.5)
        ser.close()
        return
    print(f"  Firmware phase field confirmed ({len(test_samples)} samples in 1s)")
    cmd(ser, "x", 0.5)
    time.sleep(1)

    # === MEASUREMENT 1: 5 Hz single-tone ===
    print(f"\n  === 5 Hz single-tone ({args.reps} reps × {args.duration}s) ===")
    reps_5 = []
    for rep in range(args.reps):
        configure_drive(ser, 5, single_tone=True)
        time.sleep(3)
        print(f"    Rep {rep+1}/{args.reps}...", end="", flush=True)
        samples = collect_streaming(ser, args.duration)
        print(f" {len(samples)} samples")
        reps_5.append(samples)
        cmd(ser, "x", 0.5)
        time.sleep(1)

    # === MEASUREMENT 2: 15 Hz single-tone ===
    print(f"\n  === 15 Hz single-tone ({args.reps} reps × {args.duration}s) ===")
    reps_15 = []
    for rep in range(args.reps):
        configure_drive(ser, 15, single_tone=True)
        time.sleep(3)
        print(f"    Rep {rep+1}/{args.reps}...", end="", flush=True)
        samples = collect_streaming(ser, args.duration)
        print(f" {len(samples)} samples")
        reps_15.append(samples)
        cmd(ser, "x", 0.5)
        time.sleep(1)

    ser.close()

    # === ANALYSIS ===
    print("\n" + "=" * 70)
    print("  ANALYSIS")
    print("=" * 70)

    stats_5 = analyze_one_freq(reps_5, 5, "5 Hz single-tone")
    stats_15 = analyze_one_freq(reps_15, 15, "15 Hz single-tone")

    print("\n  GROUP DELAY (5→15 Hz):")
    print("  " + "-" * 55)

    for ref_key, ref_label in [("fw", "FW-phase"), ("py", "Py-clock")]:
        gd = compute_group_delay(stats_5, stats_15, 5, 15, ref_key)
        print(f"\n    {ref_label} reference:")
        for key in sorted(gd.keys()):
            g = gd[key]
            print(f"      {key}: phi(5)={g['phi_lo']:.2f}°, "
                  f"phi(15)={g['phi_hi']:.2f}°, "
                  f"Δphi={g['dphi']:.2f}°")
            print(f"            tau={g['tau_ms']:.3f} ± "
                  f"{g['tau_sem_ms']:.3f} ms "
                  f"({g['tau_ms']*1000:.0f} ± {g['tau_sem_ms']*1000:.0f} µs)")

    print(f"\n  EGT prediction: propagation = 0")

    # Compare to phase_v1
    print("\n  COMPARISON TO PHASE_V1:")
    print("  " + "-" * 55)
    print("    Phase_v1 (Py-clock only): -7077 ± 40132 µs")

    # Save
    save = {
        "manifest": {
            "script": "coil_speed_fw_phase_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "duration_s": args.duration,
            "n_reps": args.reps,
        },
        "stats_5hz": stats_5,
        "stats_15hz": stats_15,
    }

    for ref_key in ["fw", "py"]:
        gd = compute_group_delay(stats_5, stats_15, 5, 15, ref_key)
        save[f"group_delay_{ref_key}"] = gd

    out = data_dir / "fw_phase_v1.json"
    with open(out, "w") as f:
        json.dump(save, f, indent=2, default=str)

    # Save raw per-rep data
    for freq, reps in [("5hz", reps_5), ("15hz", reps_15)]:
        for i, samples in enumerate(reps):
            rep_file = data_dir / f"raw_{freq}_rep{i}.json"
            with open(rep_file, "w") as f:
                json.dump(samples, f, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 70)


if __name__ == "__main__":
    main()
