#!/usr/bin/env python3
"""xor_amp_offset_sweep_v1.py — BOUNDARY CONDITION: M × offset interaction.

We know M-dependence is nonlinear (spike at M=1) with offsets=0.
We know the conduit recipe (c1@-90, c2@-45) opens the c0 valve.
Does the M=1 spike persist when offsets are applied? Does it shift?

Sweep: M = 0, 1, 2, 3, 4, 5 — all with conduit offsets (c1@-90, c2@-45).
Fixed: XOR two-tone L=16, T=20, TM 1, TD 100, K=0.
Full 3-channel analysis with c0 on equal footing.

Usage:
  python xor_amp_offset_sweep_v1.py --port COM10
"""
import argparse, json, time, sys, math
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


LO_FREQ = 16
HI_FREQ = 20
DIFF_FREQ = HI_FREQ - LO_FREQ

M_VALUES = [0, 1, 2, 3, 4, 5]
C1_OFFSET = -90
C2_OFFSET = -45
CONDITION_TIME = 60

WINDOW_S = 2.0
STEP_S = 1.0
ENGAGE_THRESHOLD = 50


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def phase_diff(a, b):
    d = a - b
    return math.degrees(math.atan2(math.sin(math.radians(d)),
                                    math.cos(math.radians(d))))


def start_xor_drive(ser, m_val):
    cmd(ser, "x", 0.5)
    cmd(ser, "TD 100", 0.2)
    cmd(ser, "TM 1", 0.2)
    cmd(ser, f"M {m_val}", 0.2)
    cmd(ser, "K 0", 0.2)
    cmd(ser, "O 0 0", 0.2)
    cmd(ser, f"O 1 {C1_OFFSET}", 0.2)
    cmd(ser, f"O 2 {C2_OFFSET}", 0.2)
    cmd(ser, f"T {HI_FREQ}", 0.2)
    cmd(ser, f"L {LO_FREQ}", 0.8)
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


def run_condition(ser, m_val, duration_s):
    print(f"\n    Starting XOR drive with M={m_val}, c1@{C1_OFFSET}, c2@{C2_OFFSET}...")
    start_xor_drive(ser, m_val)
    time.sleep(2.0)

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
        if now - last_print >= 20:
            print(f"      {now - t0:.0f}s / {duration_s}s ({len(samples)} samples)")
            last_print = now

    ser.write(b"g\n")
    time.sleep(0.1)
    ser.read(ser.in_waiting)
    cmd(ser, "x", 0.5)

    print(f"      Done: {len(samples)} samples")
    return samples


def analyze_condition(samples, m_val):
    if len(samples) < 200:
        return {"m": m_val, "error": "too few samples"}

    wall = np.array([s["_wall"] for s in samples])
    t_min, t_max = wall.min(), wall.max()
    duration = t_max - t_min

    n_windows = int((duration - WINDOW_S) / STEP_S) + 1
    windows = []

    for wi in range(n_windows):
        t_start = t_min + wi * STEP_S
        t_end = t_start + WINDOW_S
        mask = (wall >= t_start) & (wall < t_end)
        win = [samples[i] for i in range(len(samples)) if mask[i]]
        if len(win) < 100:
            continue

        w = {"t": round(t_start + WINDOW_S / 2, 2)}
        for ci in range(3):
            amp, phi = fast_lockin(win, DIFF_FREQ, ci)
            w[f"c{ci}_amp"] = round(amp, 2)
            w[f"c{ci}_phi"] = round(phi, 2)

        for ci in range(3):
            vals = np.array([s["ch"][ci] for s in win], dtype=np.float64)
            w[f"c{ci}_raw_std"] = round(float(np.std(vals)), 1)

        amps = [w[f"c{ci}_amp"] for ci in range(3)]
        w["all_in"] = all(a > ENGAGE_THRESHOLD for a in amps)
        w["c0_above"] = w["c0_amp"] > ENGAGE_THRESHOLD

        w["c0c1_spread"] = round(abs(phase_diff(w["c0_phi"], w["c1_phi"])), 1)
        w["c0c2_spread"] = round(abs(phase_diff(w["c0_phi"], w["c2_phi"])), 1)
        w["c1c2_spread"] = round(abs(phase_diff(w["c1_phi"], w["c2_phi"])), 1)

        total_amp = sum(amps)
        if total_amp > 0:
            w["c0_frac"] = round(w["c0_amp"] / total_amp, 3)
            w["c1_frac"] = round(w["c1_amp"] / total_amp, 3)
            w["c2_frac"] = round(w["c2_amp"] / total_amp, 3)
        else:
            w["c0_frac"] = w["c1_frac"] = w["c2_frac"] = 0

        windows.append(w)

    total = len(windows)
    if total == 0:
        return {"m": m_val, "error": "no valid windows"}

    engaged = sum(1 for w in windows if w["all_in"])
    c0_only = sum(1 for w in windows if w["c0_above"] and not w["all_in"])

    ch_stats = {}
    for ci in range(3):
        amps_all = [w[f"c{ci}_amp"] for w in windows]
        phis_all = [w[f"c{ci}_phi"] for w in windows]
        fracs_all = [w[f"c{ci}_frac"] for w in windows]

        ch_stats[f"c{ci}"] = {
            "mean_amp": round(np.mean(amps_all), 1),
            "std_amp": round(np.std(amps_all), 1),
            "max_amp": round(np.max(amps_all), 1),
            "mean_phase": round(float(np.degrees(np.arctan2(
                np.mean(np.sin(np.radians(phis_all))),
                np.mean(np.cos(np.radians(phis_all)))))), 1),
            "mean_frac": round(np.mean(fracs_all), 3),
        }

        eng_amps = [w[f"c{ci}_amp"] for w in windows if w["all_in"]]
        eng_phis = [w[f"c{ci}_phi"] for w in windows if w["all_in"]]
        if eng_amps:
            ch_stats[f"c{ci}"]["eng_mean_amp"] = round(np.mean(eng_amps), 1)

    pair_stats = {}
    for pair in ["c0c1", "c0c2", "c1c2"]:
        spreads_all = [w[f"{pair}_spread"] for w in windows]
        spreads_eng = [w[f"{pair}_spread"] for w in windows if w["all_in"]]
        pair_stats[pair] = {
            "mean_spread": round(np.mean(spreads_all), 1),
        }
        if spreads_eng:
            pair_stats[pair]["eng_mean_spread"] = round(np.mean(spreads_eng), 1)

    q1 = windows[:total//4]
    q4 = windows[-(total//4):]
    drift = {}
    for ci in range(3):
        p_start = np.mean([w[f"c{ci}_phi"] for w in q1])
        p_end = np.mean([w[f"c{ci}_phi"] for w in q4])
        drift[f"c{ci}"] = round(phase_diff(p_end, p_start), 1)

    runs = []
    current = None
    for w in windows:
        if w["all_in"]:
            if current is None:
                current = {"start": w["t"], "end": w["t"], "count": 1}
            else:
                current["end"] = w["t"]
                current["count"] += 1
        else:
            if current is not None:
                runs.append(current)
                current = None
    if current:
        runs.append(current)
    run_durs = [r["end"] - r["start"] + STEP_S for r in runs]

    return {
        "m": m_val,
        "n_windows": total, "n_samples": len(samples),
        "engagement_pct": round(100 * engaged / total, 1),
        "c0_monopoly_pct": round(100 * c0_only / total, 1),
        "n_runs": len(runs),
        "mean_run_dur": round(np.mean(run_durs), 1) if run_durs else 0,
        "max_run_dur": round(np.max(run_durs), 1) if run_durs else 0,
        "channels": ch_stats, "pairs": pair_stats, "drift": drift,
        "windows": windows,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--condition-time", type=float, default=60)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"xor_amp_offset_sweep_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    total_time = len(M_VALUES) * args.condition_time

    print()
    print("=" * 78)
    print("  XOR AMPLITUDE × OFFSET SWEEP v1 — INTERACTION TEST")
    print(f"  Drive: XOR two-tone L={LO_FREQ} Hz, T={HI_FREQ} Hz (TM 1)")
    print(f"  Sweep: M = {M_VALUES}")
    print(f"  Fixed offsets: c1@{C1_OFFSET}, c2@{C2_OFFSET} (conduit recipe)")
    print(f"  Fixed: TD 100, K 0")
    print(f"  Per condition: {args.condition_time}s continuous")
    print(f"  FULL 3-CHANNEL: c0, c1, c2 all reported equally")
    print("=" * 78)
    print(f"  Total: {total_time:.0f}s ({total_time/60:.1f} min)")
    print(f"  Output: {data_dir}")
    print("=" * 78)

    if not args.no_prompt:
        input("\n  Press Enter to start...")

    ser = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}")

    print("\n  NOISE BASELINE (drive OFF, 5s)...")
    cmd(ser, "x", 0.5)
    time.sleep(1)
    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)
    ser.reset_input_buffer()
    noise_samples = []
    t0 = time.time()
    while time.time() - t0 < 5:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    noise_samples.append(json.loads(line))
                except (json.JSONDecodeError, KeyError):
                    pass
        else:
            time.sleep(0.0003)
    ser.write(b"g\n")
    time.sleep(0.05)
    ser.read(ser.in_waiting)

    noise = {}
    for ci in range(3):
        vals = np.array([s["ch"][ci] for s in noise_samples], dtype=np.float64)
        noise[f"c{ci}"] = {"mean": round(float(np.mean(vals)), 1), "std": round(float(np.std(vals)), 1)}
    print(f"    {len(noise_samples)} samples")
    for ci in range(3):
        print(f"    c{ci}: mean={noise[f'c{ci}']['mean']:.0f}, std={noise[f'c{ci}']['std']:.0f}")

    results = []
    for m_val in M_VALUES:
        print(f"\n  === M = {m_val} (c1@{C1_OFFSET}, c2@{C2_OFFSET}) ===")
        samples = run_condition(ser, m_val, args.condition_time)
        analysis = analyze_condition(samples, m_val)
        results.append(analysis)

    ser.close()

    print(f"\n" + "=" * 78)
    print("  AMPLITUDE × OFFSET INTERACTION — FLUID RESPONSE")
    print(f"  Conduit offsets: c1@{C1_OFFSET}, c2@{C2_OFFSET}")
    print("  Compare to M sweep with offsets=0")
    print("=" * 78)

    print(f"\n  {'M':>3}  {'eng%':>6}  {'c0mono%':>8}  {'runs':>5}"
          f"  {'c0amp':>7}  {'c1amp':>7}  {'c2amp':>7}"
          f"  {'c0frac':>7}  {'c1frac':>7}  {'c2frac':>7}")
    print("  " + "-" * 82)

    for r in results:
        if "error" in r:
            print(f"  {r['m']:>3}  ERROR: {r['error']}")
            continue
        ch = r["channels"]
        print(f"  {r['m']:>3}"
              f"  {r['engagement_pct']:>5.1f}%"
              f"  {r['c0_monopoly_pct']:>7.1f}%"
              f"  {r['n_runs']:>5}"
              f"  {ch['c0']['mean_amp']:>7.1f}"
              f"  {ch['c1']['mean_amp']:>7.1f}"
              f"  {ch['c2']['mean_amp']:>7.1f}"
              f"  {ch['c0']['mean_frac']:>7.3f}"
              f"  {ch['c1']['mean_frac']:>7.3f}"
              f"  {ch['c2']['mean_frac']:>7.3f}")

    print(f"\n  PHASE RELATIONSHIPS:")
    print(f"  {'M':>3}  {'c0-c1':>8}  {'c0-c2':>8}  {'c1-c2':>8}"
          f"  {'c0drift':>8}  {'c1drift':>8}  {'c2drift':>8}")
    print("  " + "-" * 60)
    for r in results:
        if "error" in r:
            continue
        p = r["pairs"]
        d = r["drift"]
        print(f"  {r['m']:>3}"
              f"  {p['c0c1']['mean_spread']:>7.1f}°"
              f"  {p['c0c2']['mean_spread']:>7.1f}°"
              f"  {p['c1c2']['mean_spread']:>7.1f}°"
              f"  {d['c0']:>+7.1f}°"
              f"  {d['c1']:>+7.1f}°"
              f"  {d['c2']:>+7.1f}°")

    print(f"\n  WHEN ENGAGED (all 3 above threshold):")
    print(f"  {'M':>3}  {'c0amp':>7}  {'c1amp':>7}  {'c2amp':>7}"
          f"  {'c0-c1sp':>8}  {'c0-c2sp':>8}  {'c1-c2sp':>8}"
          f"  {'dur':>5}  {'max':>5}")
    print("  " + "-" * 72)
    for r in results:
        if "error" in r or r["engagement_pct"] == 0:
            if "error" not in r:
                print(f"  {r['m']:>3}  (no engagements)")
            continue
        ch = r["channels"]
        p = r["pairs"]
        print(f"  {r['m']:>3}"
              f"  {ch['c0'].get('eng_mean_amp',0):>7.0f}"
              f"  {ch['c1'].get('eng_mean_amp',0):>7.0f}"
              f"  {ch['c2'].get('eng_mean_amp',0):>7.0f}"
              f"  {p['c0c1'].get('eng_mean_spread',0):>7.1f}°"
              f"  {p['c0c2'].get('eng_mean_spread',0):>7.1f}°"
              f"  {p['c1c2'].get('eng_mean_spread',0):>7.1f}°"
              f"  {r['mean_run_dur']:>5.1f}"
              f"  {r['max_run_dur']:>5.1f}")

    print(f"\n  {'='*60}")
    eng_rates = [(r["m"], r["engagement_pct"]) for r in results if "error" not in r]
    no_offset = [0.0, 29.3, 3.4, 13.8, 17.2, 39.7]
    print(f"  COMPARISON — M sweep with vs without conduit offsets:")
    print(f"  {'M':>3}  {'offsets=0':>10}  {'conduit':>10}  {'delta':>8}")
    print(f"  " + "-" * 35)
    for i, (m, e) in enumerate(eng_rates):
        ref = no_offset[i] if i < len(no_offset) else 0
        delta = e - ref
        print(f"  {m:>3}  {ref:>9.1f}%  {e:>9.1f}%  {delta:>+7.1f}%")
    print(f"  {'='*60}")

    save = {
        "manifest": {
            "script": "xor_amp_offset_sweep_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "lo_freq_hz": LO_FREQ, "hi_freq_hz": HI_FREQ, "diff_freq_hz": DIFF_FREQ,
            "drive_mode": f"XOR two-tone TM 1, TD 100, K 0, c1@{C1_OFFSET}, c2@{C2_OFFSET}",
            "m_values": M_VALUES,
            "c1_offset": C1_OFFSET, "c2_offset": C2_OFFSET,
            "condition_time_s": args.condition_time,
            "window_s": WINDOW_S, "step_s": STEP_S,
            "engage_threshold": ENGAGE_THRESHOLD,
            "note": "M × offset interaction test. Same M sweep as v1 but with conduit offsets.",
        },
        "noise_baseline": noise,
        "conditions": [{k: v for k, v in r.items() if k != "windows"} for r in results],
        "windows": {str(r["m"]): r.get("windows", []) for r in results},
    }

    out = data_dir / "xor_amp_offset_sweep_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 78)


if __name__ == "__main__":
    main()
