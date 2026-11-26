#!/usr/bin/env python3
"""coil_speed_fw_lockin_v1.py — FIRMWARE-REFERENCED LOCK-IN MEASUREMENT.

Uses the firmware's built-in drive-referenced lock-in ('Y' command).
The firmware correlates each coil's ADC against the drive's own base-phase
accumulator (same Teensy clock, no Python drift, no serial jitter).

Output per window: {"li":1,"t_us":...,"c0":{"phi":-30.5,"mag":250,"n":1830},...}
  phi = coil phase relative to drive (degrees)
  mag = lock-in amplitude (counts)
  n   = samples integrated

The phase includes: coil response + propagation delay + ADC conversion delay.
Compare to the Python-referenced lock-in from phase_v1 to see if the
firmware reference reduces phase noise (phase_v1 group delay std was ±40 ms).

For group delay: measure at baseFreq=5 Hz, then baseFreq=15 Hz (single-tone).
  tau = -(phi_15 - phi_5) / (360° × 10 Hz)

Usage:
  python coil_speed_fw_lockin_v1.py --port COM10 [--windows 20] [--iw 2000]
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


def configure_drive(ser, base_freq, single_tone=False):
    """Configure drive at given base frequency.

    single_tone=True: TM 0 (pure square wave at base_freq, no XOR overlay).
    The XOR drive (TM 1) has NO energy at the base frequency —
    the firmware lock-in at baseFreq sees only noise with XOR.
    Single-tone drive has a strong fundamental at base_freq.
    """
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


def collect_lockin(ser, n_windows, iw_ms):
    """Collect n_windows of firmware lock-in data.

    Sends 'Y' to start, reads JSON lines, sends 'y' to stop.
    Returns list of dicts with per-coil phi, mag, n.
    """
    # Set integration window
    cmd(ser, f"IW {iw_ms}", 0.3)

    # Start lock-in
    ser.reset_input_buffer()
    ser.write(b"Y\n")
    time.sleep(0.1)

    # Consume header
    deadline = time.time() + 2.0
    while time.time() < deadline:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"hdr"') or line.startswith('R '):
                break
        time.sleep(0.01)

    results = []
    timeout = time.time() + (n_windows + 2) * iw_ms / 1000.0 + 5
    while len(results) < n_windows and time.time() < timeout:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"li":'):
                try:
                    d = json.loads(line)
                    results.append(d)
                except (json.JSONDecodeError, KeyError):
                    pass
        else:
            time.sleep(0.01)

    # Stop lock-in
    ser.write(b"y\n")
    time.sleep(0.1)
    ser.read(ser.in_waiting)

    return results


def analyze_frequency(results, freq_hz, label):
    """Analyze lock-in results at a single frequency."""
    print(f"\n  {label} ({freq_hz} Hz):")
    print(f"    Windows: {len(results)}")

    if not results:
        print("    NO DATA")
        return {}

    stats = {}
    for ci in range(3):
        key = f"c{ci}"
        phis = [r[key]["phi"] for r in results if key in r]
        mags = [r[key]["mag"] for r in results if key in r]
        ns = [r[key]["n"] for r in results if key in r]

        if not phis:
            continue

        phi_arr = np.array(phis)
        mag_arr = np.array(mags)

        # Circular mean for phase
        phi_rad = np.deg2rad(phi_arr)
        mean_sin = np.mean(np.sin(phi_rad))
        mean_cos = np.mean(np.cos(phi_rad))
        circ_mean_deg = np.rad2deg(np.arctan2(mean_sin, mean_cos))
        circ_std_deg = np.rad2deg(np.sqrt(-2 * np.log(
            np.sqrt(mean_sin**2 + mean_cos**2))))

        print(f"    c{ci}:")
        print(f"      Phase: {circ_mean_deg:.2f}° ± {circ_std_deg:.2f}° "
              f"(circular)")
        print(f"      Amp:   {np.mean(mag_arr):.1f} ± {np.std(mag_arr):.1f}")
        print(f"      N/win: {int(np.mean(ns))}")
        print(f"      Phase range: {np.min(phi_arr):.2f}° to "
              f"{np.max(phi_arr):.2f}°")

        # Convert phase std to time
        time_std_ms = circ_std_deg / (360.0 * freq_hz) * 1000
        time_sem_ms = time_std_ms / np.sqrt(len(phis))
        print(f"      Phase→time std: {time_std_ms:.3f} ms, "
              f"SEM: {time_sem_ms:.3f} ms")

        stats[f"c{ci}"] = {
            "phi_mean_deg": round(circ_mean_deg, 3),
            "phi_std_deg": round(circ_std_deg, 3),
            "mag_mean": round(float(np.mean(mag_arr)), 1),
            "mag_std": round(float(np.std(mag_arr)), 1),
            "n_windows": len(phis),
            "time_std_ms": round(time_std_ms, 4),
            "time_sem_ms": round(time_sem_ms, 4),
        }

    return stats


def compute_group_delay(stats_lo, stats_hi, f_lo, f_hi):
    """Compute group delay from phases at two frequencies."""
    print(f"\n  GROUP DELAY ({f_lo}→{f_hi} Hz):")
    print("  " + "-" * 50)

    gd = {}
    for ci in range(3):
        key = f"c{ci}"
        if key not in stats_lo or key not in stats_hi:
            continue

        phi_lo = stats_lo[key]["phi_mean_deg"]
        phi_hi = stats_hi[key]["phi_mean_deg"]
        dphi = phi_hi - phi_lo
        df = f_hi - f_lo

        # Group delay: -dphi / (360 * df)
        tau_ms = -dphi / (360.0 * df) * 1000
        # Uncertainty: combine SEMs
        sem_lo = stats_lo[key]["time_sem_ms"] * f_lo * 360
        sem_hi = stats_hi[key]["time_sem_ms"] * f_hi * 360
        dphi_sem = np.sqrt(sem_lo**2 + sem_hi**2)
        tau_sem_ms = dphi_sem / (360.0 * df) * 1000

        print(f"    c{ci}:")
        print(f"      phi({f_lo}Hz) = {phi_lo:.2f}°, "
              f"phi({f_hi}Hz) = {phi_hi:.2f}°")
        print(f"      Δphi = {dphi:.2f}°")
        print(f"      tau = {tau_ms:.3f} ms ± {tau_sem_ms:.3f} ms")

        gd[key] = {
            "phi_lo_deg": phi_lo,
            "phi_hi_deg": phi_hi,
            "dphi_deg": round(dphi, 3),
            "tau_ms": round(tau_ms, 3),
            "tau_sem_ms": round(tau_sem_ms, 3),
        }

    return gd


def main():
    ap = argparse.ArgumentParser(
        description="Firmware-referenced lock-in coil speed measurement")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--windows", type=int, default=20,
                    help="Lock-in windows per frequency")
    ap.add_argument("--iw", type=int, default=2000,
                    help="Integration window (ms)")
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"fw_lockin_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total_time_s = 2 * (args.windows * args.iw / 1000 + 10)

    print()
    print("=" * 70)
    print("  FIRMWARE-REFERENCED LOCK-IN COIL SPEED MEASUREMENT v1")
    print("  Drive's own phase accumulator as lock-in reference")
    print("=" * 70)
    print(f"  Windows: {args.windows} per frequency")
    print(f"  Integration: {args.iw} ms per window")
    print(f"  Frequencies: 5 Hz, 15 Hz (both single-tone, TM 0)")
    print(f"  Est. time: {total_time_s:.0f}s")
    print(f"  Output: {data_dir}")
    print("=" * 70)

    if not args.no_prompt:
        input("\n  Press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    # === MEASUREMENT 1: 5 Hz single-tone ===
    # XOR drive (TM 1) has NO energy at baseFreq — firmware lock-in sees noise.
    # Single-tone (TM 0) has a strong fundamental. Use single-tone for both.
    print("\n  Configuring single-tone drive at 5 Hz...")
    configure_drive(ser, 5, single_tone=True)
    time.sleep(3)

    print(f"  Collecting {args.windows} lock-in windows at 5 Hz "
          f"({args.iw}ms each)...")
    results_5 = collect_lockin(ser, args.windows, args.iw)
    print(f"  Got {len(results_5)} windows")

    # Stop drive
    cmd(ser, "x", 0.5)
    time.sleep(1)

    # === MEASUREMENT 2: 15 Hz single-tone ===
    print("\n  Configuring single-tone drive at 15 Hz...")
    configure_drive(ser, 15, single_tone=True)
    time.sleep(3)

    print(f"  Collecting {args.windows} lock-in windows at 15 Hz "
          f"({args.iw}ms each)...")
    results_15 = collect_lockin(ser, args.windows, args.iw)
    print(f"  Got {len(results_15)} windows")

    # Stop drive
    cmd(ser, "x", 0.5)
    ser.close()

    # === ANALYSIS ===
    print("\n" + "=" * 70)
    print("  ANALYSIS")
    print("=" * 70)

    stats_5 = analyze_frequency(results_5, 5, "5 Hz single-tone")
    stats_15 = analyze_frequency(results_15, 15, "15 Hz single-tone")

    gd = compute_group_delay(stats_5, stats_15, 5, 15)

    # Compare to phase_v1 Python-referenced results
    print("\n  COMPARISON TO PHASE_V1 (Python-referenced lock-in):")
    print("  " + "-" * 50)
    print("    Phase_v1 group delay: -7077 ± 40132 µs (5 reps)")
    if gd:
        for key in sorted(gd.keys()):
            g = gd[key]
            print(f"    FW lock-in {key}: {g['tau_ms']*1000:.0f} ± "
                  f"{g['tau_sem_ms']*1000:.0f} µs")

    print(f"\n    EGT prediction: propagation = 0")

    # Save
    save = {
        "manifest": {
            "script": "coil_speed_fw_lockin_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "iw_ms": args.iw,
            "n_windows": args.windows,
        },
        "results_5hz": results_5,
        "results_15hz": results_15,
        "stats_5hz": stats_5,
        "stats_15hz": stats_15,
        "group_delay": gd,
    }

    out = data_dir / "fw_lockin_v1.json"
    with open(out, "w") as f:
        json.dump(save, f, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 70)


if __name__ == "__main__":
    main()
