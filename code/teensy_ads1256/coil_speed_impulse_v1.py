#!/usr/bin/env python3
"""coil_speed_impulse_v1.py — DRIVE-STOP IMPULSE MEASUREMENT.

Measures propagation delay by detecting when the ADC response stops
oscillating after the drive GPIO is turned off.

Why this is better than phase_v1:
  - Phase method: limited by coil dispersion (±40 ms)
  - Toggle-START: limited by drive ramp-up (±50 ms, 5 Hz period)
  - Drive-STOP: GPIO goes low instantly, coil field decays at L/R
    time constant (~10-300 µs). No ramp-up. Resolution = sample
    interval / sqrt(12·N) ≈ 15 µs at 100 reps.

Method:
  1. Drive at sweet spot (steady state, 1s settle)
  2. Stream ADC with firmware timestamps + Python timestamps
  3. Send 'x' at precise Python time → drive GPIO goes low
  4. Record all ADC samples for 500ms after stop
  5. Offline: find transition via envelope drop (Hilbert or running pp)
  6. Compute delay = Python_send → firmware_transition - electronics
  7. Repeat 100+ times, report statistics

Electronic chain (from latency_budget_v1):
  Serial one-way:  ~185 µs
  ADC conversion:  ~527 µs
  Total:           ~712 µs

Residual = measured - 712 µs = coil_decay + propagation
EGT prediction: propagation = 0

Usage:
  python coil_speed_impulse_v1.py --port COM10 [--reps 100]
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
    ("L 5",     0.8),
]

SERIAL_ONEWAY_US = 185   # from budget v1 (370 round-trip / 2)
ADC_CONVERSION_US = 527  # from budget v1
ELECTRONIC_US = SERIAL_ONEWAY_US + ADC_CONVERSION_US  # 712 µs


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    resp = ser.read(ser.in_waiting or 1).decode(errors="replace").strip()
    return resp


def configure_drive(ser):
    for c, w in SWEET_SPOT_SEQ:
        resp = cmd(ser, c, w)
    # consume header
    deadline = time.time() + 2.0
    while time.time() < deadline:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"hdr"'):
                break
        time.sleep(0.01)


def collect_samples(ser, duration_s):
    """Stream ADC, return list of dicts with t_us, ch, t_recv_ns."""
    samples = []
    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)
    ser.reset_input_buffer()

    t0 = time.time()
    while time.time() - t0 < duration_s:
        if ser.in_waiting:
            t_recv = time.perf_counter_ns()
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    d = json.loads(line)
                    d["t_recv_ns"] = t_recv
                    samples.append(d)
                except (json.JSONDecodeError, KeyError):
                    pass
        else:
            time.sleep(0.0003)
    return samples


def find_envelope_drop(samples, ref_pp, channel=2, threshold_frac=0.25,
                       window=10):
    """Find the first sample where the signal envelope drops.

    Uses a sliding-window peak-to-peak on the specified channel.
    Returns index into samples list, or None.
    """
    vals = [s["ch"][channel] for s in samples]
    if len(vals) < window + 5:
        return None

    thresh = ref_pp * threshold_frac
    if thresh < 30:
        thresh = 30

    for i in range(window, len(vals)):
        win = vals[i - window:i]
        pp = max(win) - min(win)
        if pp < thresh:
            return i - window  # first sample of the flat window
    return None


def one_rep(ser, rep_num, ref_stats):
    """Run one drive-stop measurement using g→x→G burst.

    The firmware does NOT process drive commands during streaming mode.
    So we: stop streaming (g), stop drive (x), restart streaming (G),
    then detect whether the first post-G samples are flat (drive off)
    or still oscillating (drive still ramping down).

    Returns dict with timing data, or None on failure.
    """
    # Settle (drive already configured from previous rep or initial setup)
    time.sleep(0.3)

    # Collect 0.5s reference (drive ON) to verify signal present
    ref = collect_samples(ser, 0.5)
    if len(ref) < 200:
        return None

    ser.write(b"g\n")
    time.sleep(0.05)

    # Verify signal is present
    c2_vals = [s["ch"][2] for s in ref[-100:]]
    pp = max(c2_vals) - min(c2_vals)
    if pp < 50:
        return None

    # Last reference sample firmware timestamp
    t_us_last_ref = ref[-1]["t_us"]

    # Reference statistics for each channel
    ref_means = {}
    ref_pps = {}
    for ch_idx in [1, 2]:
        vals = [s["ch"][ch_idx] for s in ref[-200:]]
        ref_means[ch_idx] = np.mean(vals)
        ref_pps[ch_idx] = max(vals) - min(vals)

    # === THE MEASUREMENT: g→x→G burst ===
    # Stop streaming so firmware processes drive commands
    ser.reset_input_buffer()

    # Burst: stop streaming, stop drive, restart streaming
    # Send as one write for minimum gap
    t_burst_ns = time.perf_counter_ns()
    ser.write(b"g\nx\nG\n")

    # The firmware processes sequentially:
    #   g → stop streaming (immediate)
    #   x → stop drive GPIO (immediate, coil decays at L/R)
    #   G → restart streaming, first sample after ADC conversion

    # Collect post-burst samples for 500ms
    post = []
    deadline = time.time() + 0.5
    while time.time() < deadline:
        if ser.in_waiting:
            t_recv = time.perf_counter_ns()
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    d = json.loads(line)
                    d["t_recv_ns"] = t_recv
                    post.append(d)
                except:
                    pass
            elif line.startswith('{"hdr"'):
                pass  # header after G restart
        else:
            time.sleep(0.0003)

    # Stop streaming
    ser.write(b"g\n")
    time.sleep(0.05)
    ser.read(ser.in_waiting)

    if len(post) < 20:
        return None

    # === OFFLINE ANALYSIS ===
    result = {
        "rep": rep_num,
        "t_burst_ns": t_burst_ns,
        "n_post": len(post),
        "ref_pp_c2": pp,
        "t_us_last_ref": t_us_last_ref,
        "t_us_first_post": post[0]["t_us"],
        "gap_us": post[0]["t_us"] - t_us_last_ref,
    }

    for ch_idx, ch_name in [(1, "c1"), (2, "c2")]:
        vals = [s["ch"][ch_idx] for s in post]
        ch_pp = ref_pps[ch_idx]
        ch_mean = ref_means[ch_idx]

        # Check first 20 samples: are they flat or oscillating?
        early_vals = vals[:20]
        early_pp = max(early_vals) - min(early_vals)
        early_dev = [abs(v - ch_mean) for v in early_vals]

        # Classification: oscillating if early_pp > 50% of reference pp
        is_flat = early_pp < (ch_pp * 0.25)
        result[f"{ch_name}_early_pp"] = early_pp
        result[f"{ch_name}_ref_pp"] = ch_pp
        result[f"{ch_name}_is_flat"] = is_flat

        if is_flat:
            # Drive already stopped before first sample arrived
            # Latency < gap between g→x→G processing + first ADC
            first_recv = post[0]["t_recv_ns"]
            result[f"{ch_name}_lat_py_us"] = (first_recv - t_burst_ns) / 1000
            result[f"{ch_name}_det_idx"] = 0
        else:
            # Drive still oscillating — find the transition
            drop_idx = find_envelope_drop(
                post, ch_pp, channel=ch_idx,
                threshold_frac=0.25, window=8)
            if drop_idx is not None:
                det_sample = post[drop_idx]
                lat_py_ns = det_sample["t_recv_ns"] - t_burst_ns
                result[f"{ch_name}_lat_py_us"] = lat_py_ns / 1000
                result[f"{ch_name}_det_idx"] = drop_idx
                if drop_idx > 0:
                    dt_fw_us = det_sample["t_us"] - post[0]["t_us"]
                    result[f"{ch_name}_dt_fw_us"] = dt_fw_us
            else:
                result[f"{ch_name}_det_idx"] = None

        # Diagnostic: first 10 samples with deviations
        diag = []
        for j in range(min(10, len(post))):
            s = post[j]
            diag.append({
                "idx": j,
                "t_us": s["t_us"],
                "val": s["ch"][ch_idx],
                "dev": abs(s["ch"][ch_idx] - ch_mean),
                "t_recv_us": (s["t_recv_ns"] - t_burst_ns) / 1000,
            })
        result[f"{ch_name}_diag"] = diag

    # Restart drive for next rep
    for c, w in SWEET_SPOT_SEQ:
        ser.write((c + "\n").encode())
        time.sleep(w)
    deadline_hdr = time.time() + 2.0
    while time.time() < deadline_hdr:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"hdr"'):
                break
        time.sleep(0.01)

    return result


def analyze_results(results):
    """Print analysis of all reps."""
    print("\n" + "=" * 70)
    print("  DRIVE-STOP IMPULSE — ANALYSIS")
    print("=" * 70)

    # Gap statistics (firmware time between last ref sample and first post)
    gaps = [r["gap_us"] for r in results if "gap_us" in r]
    if gaps:
        gap_arr = np.array(gaps)
        print(f"\n  Firmware gap (last_ref → first_post):")
        print(f"    Mean: {np.mean(gap_arr):.0f} µs  "
              f"({np.mean(gap_arr)/1000:.1f} ms)")
        print(f"    Std:  {np.std(gap_arr):.0f} µs")

    for ch_name in ["c1", "c2"]:
        # Flat/oscillating classification
        flat_count = sum(1 for r in results
                         if r.get(f"{ch_name}_is_flat") is True)
        osc_count = sum(1 for r in results
                        if r.get(f"{ch_name}_is_flat") is False)
        early_pps = [r[f"{ch_name}_early_pp"] for r in results
                     if f"{ch_name}_early_pp" in r]
        ref_pps = [r[f"{ch_name}_ref_pp"] for r in results
                   if f"{ch_name}_ref_pp" in r]

        print(f"\n  {ch_name}:")
        print(f"    Flat (drive stopped): {flat_count}/{len(results)}")
        print(f"    Still oscillating:    {osc_count}/{len(results)}")
        if early_pps:
            print(f"    Early pp (first 20):  "
                  f"mean {np.mean(early_pps):.0f}  "
                  f"ref mean {np.mean(ref_pps):.0f}  "
                  f"ratio {np.mean(early_pps)/max(np.mean(ref_pps),1):.3f}")

        py_lats = [r[f"{ch_name}_lat_py_us"]
                   for r in results
                   if r.get(f"{ch_name}_lat_py_us") is not None]
        det_idxs = [r[f"{ch_name}_det_idx"]
                    for r in results
                    if r.get(f"{ch_name}_det_idx") is not None]

        if py_lats:
            n = len(py_lats)
            py_arr = np.array(py_lats)
            print(f"    Python-side latency (burst→recv first flat):")
            print(f"      Mean:   {np.mean(py_arr):.0f} µs  "
                  f"({np.mean(py_arr)/1000:.1f} ms)")
            print(f"      Median: {np.median(py_arr):.0f} µs  "
                  f"({np.median(py_arr)/1000:.1f} ms)")
            print(f"      Std:    {np.std(py_arr):.0f} µs")
            print(f"      Min:    {np.min(py_arr):.0f} µs  "
                  f"Max: {np.max(py_arr):.0f} µs")
            print(f"      SEM:    ±{np.std(py_arr)/np.sqrt(n):.0f} µs")

        if det_idxs:
            idx_arr = np.array([x for x in det_idxs if x is not None])
            if len(idx_arr) > 0:
                print(f"    Detection sample index:")
                print(f"      Mean: {np.mean(idx_arr):.1f}  "
                      f"Median: {np.median(idx_arr):.0f}  "
                      f"Min: {np.min(idx_arr)}  "
                      f"Max: {np.max(idx_arr)}")

    # --- DECOMPOSITION ---
    print("\n  DECOMPOSITION")
    print("  " + "-" * 50)
    print(f"    Electronic chain (one-way): {ELECTRONIC_US} µs")
    print(f"      Serial one-way:  {SERIAL_ONEWAY_US} µs")
    print(f"      ADC conversion:  {ADC_CONVERSION_US} µs")
    print(f"    g→x→G burst: 3 commands × serial_one_way ≈ "
          f"{SERIAL_ONEWAY_US * 3} µs")

    c2_py = [r["c2_lat_py_us"] for r in results
             if r.get("c2_lat_py_us") is not None]
    c2_flat = sum(1 for r in results if r.get("c2_is_flat") is True)

    if c2_py:
        py_med = np.median(c2_py)
        # For the burst method: measured = burst_serial_time +
        #   g_process + x_process + coil_decay + G_process +
        #   ADC_conversion + serial_recv
        burst_serial = SERIAL_ONEWAY_US * 3  # 555 µs for 3 commands
        fw_process = 30  # rough: 3 × 10 µs
        py_residual = py_med - burst_serial - fw_process - ADC_CONVERSION_US - SERIAL_ONEWAY_US
        print(f"\n    Python-side median:     {py_med:.0f} µs "
              f"({py_med/1000:.1f} ms)")
        print(f"    Burst serial (3 cmds):  -{burst_serial} µs")
        print(f"    FW processing (3×10):   -{fw_process} µs")
        print(f"    ADC conversion:         -{ADC_CONVERSION_US} µs")
        print(f"    Serial recv:            -{SERIAL_ONEWAY_US} µs")
        print(f"    RESIDUAL:               {py_residual:.0f} µs")
        print(f"      = coil_decay + propagation")

        sem = np.std(c2_py) / np.sqrt(len(c2_py))
        print(f"\n    SEM:    ±{sem:.0f} µs")
        print(f"    Resolution (2×SEM): ±{2*sem:.0f} µs")

    if gaps:
        gap_med = np.median(gaps)
        print(f"\n    Firmware gap median: {gap_med:.0f} µs "
              f"({gap_med/1000:.1f} ms)")

    print(f"\n    EGT prediction: propagation = 0")
    if c2_flat == len(results) and len(results) > 0:
        print(f"    ALL {len(results)} reps: first sample already flat")
        print(f"    → Drive stopped within the g→x→G gap")
        if gaps:
            print(f"    → Propagation + coil_decay < {np.max(gaps):.0f} µs")
            print(f"    VERDICT: CONSISTENT WITH ZERO "
                  f"(bounded by gap)")
    elif c2_py:
        if abs(py_residual) < 2 * sem:
            print(f"    VERDICT: CONSISTENT WITH ZERO "
                  f"(|residual| < 2×SEM)")
        else:
            print(f"    VERDICT: RESIDUAL {py_residual:.0f} µs "
                  f"(> 2×{sem:.0f} SEM)")

    decomp = {
        "c2_py_median_us": round(np.median(c2_py), 1) if c2_py else None,
        "c2_flat_count": c2_flat,
        "total_reps": len(results),
        "electronic_us": ELECTRONIC_US,
        "gap_median_us": round(np.median(gaps), 1) if gaps else None,
    }
    if c2_py:
        decomp["py_residual_us"] = round(py_residual, 1)
        decomp["sem_us"] = round(sem, 1)
    return decomp


def main():
    ap = argparse.ArgumentParser(
        description="Drive-stop impulse coil speed measurement")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--reps", type=int, default=100)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"coil_impulse_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    print()
    print("=" * 70)
    print("  DRIVE-STOP IMPULSE COIL SPEED MEASUREMENT v1")
    print("  Oscillation stop detection (no ramp-up ambiguity)")
    print("=" * 70)
    print(f"  Drive: L 5.0 Hz, T 15.0 Hz (sweet spot)")
    print(f"  Reps: {args.reps}")
    print(f"  Electronic chain: {ELECTRONIC_US} µs "
          f"(serial {SERIAL_ONEWAY_US} + ADC {ADC_CONVERSION_US})")
    print(f"  Expected resolution: "
          f"~{546/math.sqrt(12*args.reps):.0f} µs "
          f"(sample_interval/√(12N))")
    print(f"  EGT prediction: propagation = 0")
    print(f"  Output: {data_dir}")
    print("=" * 70)

    if not args.no_prompt:
        input("\n  Press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    # Initial drive configuration
    print("\n  Configuring sweet spot drive...")
    configure_drive(ser)
    time.sleep(2)

    # Collect reference statistics
    print("  Collecting reference signal...")
    ref = collect_samples(ser, 2.0)
    ser.write(b"g\n")
    time.sleep(0.1)

    if len(ref) < 500:
        sys.exit("ERROR: insufficient reference data")

    c1_ref = [s["ch"][1] for s in ref[-300:]]
    c2_ref = [s["ch"][2] for s in ref[-300:]]
    c2_pp = max(c2_ref) - min(c2_ref)
    c1_pp = max(c1_ref) - min(c1_ref)
    dt = np.diff([s["t_us"] for s in ref])
    sps = 1e6 / np.mean(dt)

    print(f"  Reference: {len(ref)} samples, {sps:.0f} SPS")
    print(f"  c1 peak-to-peak: {c1_pp:.0f} counts")
    print(f"  c2 peak-to-peak: {c2_pp:.0f} counts")
    print(f"  Sample interval: {np.mean(dt):.0f} µs")

    ref_stats = {
        "c1_pp": c1_pp, "c2_pp": c2_pp,
        "sps": sps, "sample_interval_us": np.mean(dt),
    }

    # Run measurements
    print(f"\n  Running {args.reps} drive-stop reps...")
    results = []
    for i in range(args.reps):
        r = one_rep(ser, i + 1, ref_stats)
        if r is not None:
            results.append(r)
        if (i + 1) % 10 == 0:
            flat = sum(1 for r in results if r.get("c2_is_flat") is True)
            osc = sum(1 for r in results if r.get("c2_is_flat") is False)
            lats = [r["c2_lat_py_us"]/1000 for r in results
                    if r.get("c2_lat_py_us") is not None]
            med = f"{np.median(lats):.1f}" if lats else "?"
            print(f"    {i+1}/{args.reps}: flat {flat}, osc {osc}, "
                  f"c2 lat {med} ms")

    ser.close()

    print(f"\n  Completed: {len(results)}/{args.reps} successful reps")

    # Analysis
    decomp = analyze_results(results)

    # Save
    save = {
        "manifest": {
            "script": "coil_speed_impulse_v1.py",
            "version": "1.1",
            "timestamp": ts,
            "drive": {"L": 5, "T": 15, "TM": 1, "M": 3, "K": 0, "TD": 100},
            "reps_requested": args.reps,
            "reps_successful": len(results),
            "firmware": fw,
            "port": args.port,
        },
        "reference": ref_stats,
        "results": results,
        "decomposition": decomp,
    }

    out = data_dir / "coil_impulse_v1.json"
    with open(out, "w") as f:
        json.dump(save, f, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 70)


if __name__ == "__main__":
    main()
