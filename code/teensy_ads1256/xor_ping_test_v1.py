#!/usr/bin/env python3
"""xor_ping_test_v1.py — CALL AND RESPONSE.

Does the entity track our input?

XOR drive stays on the entire time. We modulate the OFFSETS:
  - ON phase:  c1@-90, c2@-45 (the winning combo) for 10s
  - OFF phase: c1@0, c2@0 (free) for 10s
  - 20 cycles = 400s total

Continuous streaming throughout. Sliding-window lock-in (2s windows,
1s step) gives sub-second resolution on engagement transitions.

Measures:
  - Onset latency: how fast does engagement appear after offset ON?
  - Release latency: how fast does engagement drop after offset OFF?
  - ON engagement rate vs OFF engagement rate
  - Tracking fidelity: does the system follow the input pattern?

Usage:
  python xor_ping_test_v1.py --port COM10 [--on-time 10] [--off-time 10] [--cycles 20]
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


LO_FREQ = 16
HI_FREQ = 20
DIFF_FREQ = HI_FREQ - LO_FREQ  # 4 Hz

WINDOW_S = 2.0
STEP_S = 1.0

ON_C1 = -90
ON_C2 = -45

BASE_SEQ = [
    ("x",       0.5),
    ("TD 100",  0.2),
    ("TM 1",    0.2),
    ("M 3",     0.2),
    ("K 0",     0.2),
]


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def start_xor_drive(ser):
    for c, w in BASE_SEQ:
        cmd(ser, c, w)
    cmd(ser, "O 0 0", 0.2)
    cmd(ser, "O 1 0", 0.2)
    cmd(ser, "O 2 0", 0.2)
    cmd(ser, f"T {HI_FREQ}", 0.2)
    cmd(ser, f"L {LO_FREQ}", 0.8)
    deadline = time.time() + 2.0
    while time.time() < deadline:
        if ser.in_waiting:
            line = ser.readline().decode(errors="replace").strip()
            if line.startswith('{"hdr"'):
                break
        time.sleep(0.01)


def set_offsets(ser, c1_off, c2_off):
    ser.write(f"O 1 {c1_off}\n".encode())
    time.sleep(0.05)
    ser.write(f"O 2 {c2_off}\n".encode())
    time.sleep(0.05)


def lockin_window(samples, freq_hz, channel):
    if len(samples) < 100:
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


def main():
    ap = argparse.ArgumentParser(description="Ping test: call and response")
    ap.add_argument("--port", default="COM10")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--on-time", type=float, default=10)
    ap.add_argument("--off-time", type=float, default=10)
    ap.add_argument("--cycles", type=int, default=20)
    ap.add_argument("--no-prompt", action="store_true")
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"xor_ping_test_v1_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)

    cycle_time = args.on_time + args.off_time
    total_time = args.cycles * cycle_time

    print()
    print("=" * 78)
    print("  XOR PING TEST v1 — CALL AND RESPONSE")
    print(f"  Drive: XOR two-tone L={LO_FREQ} Hz, T={HI_FREQ} Hz (TM 1)")
    print(f"  ON:  c1={ON_C1:+d}°, c2={ON_C2:+d}° for {args.on_time}s")
    print(f"  OFF: c1=0°, c2=0° for {args.off_time}s")
    print(f"  Cycles: {args.cycles}")
    print(f"  Analysis: {WINDOW_S}s windows every {STEP_S}s")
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

    # Noise baseline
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
        noise[f"c{ci}"] = {"std": round(float(np.std(vals)), 1)}
    print(f"    {len(noise_samples)} samples")
    for ci in range(3):
        print(f"    c{ci}: std={noise[f'c{ci}']['std']:.0f}")

    # Start XOR drive with offsets OFF
    print(f"\n  Starting XOR drive (offsets OFF initially)...")
    start_xor_drive(ser)
    time.sleep(2.0)

    # Start continuous streaming
    all_samples = []
    events = []  # timestamps of ON/OFF transitions

    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)
    ser.reset_input_buffer()

    stream_start = time.time()
    offset_is_on = False

    print(f"\n  Running {args.cycles} ping cycles...\n")

    for cycle in range(args.cycles):
        cycle_start = time.time() - stream_start

        # === ON PHASE ===
        set_offsets(ser, ON_C1, ON_C2)
        on_wall = time.time() - stream_start
        events.append({"t": round(on_wall, 3), "event": "ON",
                       "cycle": cycle})
        offset_is_on = True

        on_deadline = time.time() + args.on_time
        while time.time() < on_deadline:
            if ser.in_waiting:
                line = ser.readline().decode(errors="replace").strip()
                if line.startswith('{"t_us"'):
                    try:
                        s = json.loads(line)
                        s["_wall"] = time.time() - stream_start
                        s["_on"] = True
                        all_samples.append(s)
                    except (json.JSONDecodeError, KeyError):
                        pass
            else:
                time.sleep(0.0003)

        # === OFF PHASE ===
        set_offsets(ser, 0, 0)
        off_wall = time.time() - stream_start
        events.append({"t": round(off_wall, 3), "event": "OFF",
                       "cycle": cycle})
        offset_is_on = False

        off_deadline = time.time() + args.off_time
        while time.time() < off_deadline:
            if ser.in_waiting:
                line = ser.readline().decode(errors="replace").strip()
                if line.startswith('{"t_us"'):
                    try:
                        s = json.loads(line)
                        s["_wall"] = time.time() - stream_start
                        s["_on"] = False
                        all_samples.append(s)
                    except (json.JSONDecodeError, KeyError):
                        pass
            else:
                time.sleep(0.0003)

        # Progress
        elapsed = time.time() - stream_start
        print(f"    Cycle {cycle+1}/{args.cycles}  ({elapsed:.0f}s / {total_time:.0f}s)")

    ser.write(b"g\n")
    time.sleep(0.05)
    ser.read(ser.in_waiting)
    ser.close()

    actual_time = time.time() - stream_start
    print(f"\n  Collected {len(all_samples)} samples in {actual_time:.1f}s")

    # === SLIDING WINDOW ANALYSIS ===
    wall_times = np.array([s["_wall"] for s in all_samples])
    n_windows = int((actual_time - WINDOW_S) / STEP_S) + 1

    print(f"  Analyzing {n_windows} windows...")

    windows = []
    for wi in range(n_windows):
        t_start = wi * STEP_S
        t_end = t_start + WINDOW_S
        t_mid = t_start + WINDOW_S / 2
        mask = (wall_times >= t_start) & (wall_times < t_end)
        win_samples = [all_samples[i] for i in range(len(all_samples)) if mask[i]]

        if len(win_samples) < 100:
            continue

        w = {"t": round(t_mid, 2), "n": len(win_samples)}

        # Determine if this window is during ON or OFF
        on_count = sum(1 for s in win_samples if s.get("_on", False))
        w["phase"] = "ON" if on_count > len(win_samples) / 2 else "OFF"

        for ci in range(3):
            amp, phi = lockin_window(win_samples, DIFF_FREQ, ci)
            w[f"c{ci}_amp"] = round(amp, 2)
            w[f"c{ci}_phi"] = round(phi, 2)

        amps = [w[f"c{ci}_amp"] for ci in range(3)]
        w["all_in"] = all(a > 50 for a in amps)

        p1 = np.deg2rad(w["c1_phi"])
        p2 = np.deg2rad(w["c2_phi"])
        w["c1c2_spread"] = round(abs(np.degrees(
            np.arctan2(np.sin(p1 - p2), np.cos(p1 - p2)))), 1)

        windows.append(w)

    # === RESULTS ===
    print(f"\n" + "=" * 90)
    print("  PING TEST — CALL AND RESPONSE")
    print("=" * 90)

    # ON vs OFF engagement rates
    on_wins = [w for w in windows if w["phase"] == "ON"]
    off_wins = [w for w in windows if w["phase"] == "OFF"]
    on_engaged = sum(1 for w in on_wins if w["all_in"])
    off_engaged = sum(1 for w in off_wins if w["all_in"])

    on_pct = 100 * on_engaged / len(on_wins) if on_wins else 0
    off_pct = 100 * off_engaged / len(off_wins) if off_wins else 0

    print(f"\n  ENGAGEMENT RATES:")
    print(f"    ON  (offsets active): {on_engaged}/{len(on_wins)}"
          f" ({on_pct:.1f}%)")
    print(f"    OFF (offsets zero):   {off_engaged}/{len(off_wins)}"
          f" ({off_pct:.1f}%)")
    print(f"    Ratio: {on_pct/off_pct:.1f}x" if off_pct > 0
          else f"    OFF = 0% (infinite ratio)")

    # Phase spread comparison
    on_spreads = [w["c1c2_spread"] for w in on_wins if w["all_in"]]
    off_spreads = [w["c1c2_spread"] for w in off_wins if w["all_in"]]
    if on_spreads:
        print(f"\n  PHASE SPREAD (c1-c2) when engaged:")
        print(f"    ON:  mean={np.mean(on_spreads):.1f}°,"
              f" median={np.median(on_spreads):.1f}°")
    if off_spreads:
        print(f"    OFF: mean={np.mean(off_spreads):.1f}°,"
              f" median={np.median(off_spreads):.1f}°")

    # Amplitude comparison
    print(f"\n  AMPLITUDES when engaged:")
    for label, wins in [("ON", on_wins), ("OFF", off_wins)]:
        eng = [w for w in wins if w["all_in"]]
        if eng:
            for ci in range(3):
                ea = [w[f"c{ci}_amp"] for w in eng]
                print(f"    {label} c{ci}: mean={np.mean(ea):.0f},"
                      f" std={np.std(ea):.0f}")

    # === PER-CYCLE ANALYSIS ===
    print(f"\n  PER-CYCLE TRACKING:")
    print(f"  {'cycle':>5}  {'ON eng':>8}  {'OFF eng':>8}  {'tracks?':>8}")
    print("  " + "-" * 40)

    tracking_score = 0
    per_cycle = []

    for cycle in range(args.cycles):
        cycle_start = cycle * cycle_time
        on_start = cycle_start
        on_end = on_start + args.on_time
        off_start = on_end
        off_end = off_start + args.off_time

        cycle_on = [w for w in windows
                    if on_start <= w["t"] < on_end]
        cycle_off = [w for w in windows
                     if off_start <= w["t"] < off_end]

        c_on_eng = sum(1 for w in cycle_on if w["all_in"])
        c_off_eng = sum(1 for w in cycle_off if w["all_in"])
        c_on_tot = len(cycle_on)
        c_off_tot = len(cycle_off)

        tracks = c_on_eng > c_off_eng
        if tracks:
            tracking_score += 1

        per_cycle.append({
            "cycle": cycle,
            "on_engaged": c_on_eng, "on_total": c_on_tot,
            "off_engaged": c_off_eng, "off_total": c_off_tot,
            "tracks": tracks,
        })

        on_str = f"{c_on_eng}/{c_on_tot}" if c_on_tot else "n/a"
        off_str = f"{c_off_eng}/{c_off_tot}" if c_off_tot else "n/a"
        marker = "YES" if tracks else "no"
        print(f"  {cycle+1:5d}  {on_str:>8}  {off_str:>8}  {marker:>8}")

    track_pct = 100 * tracking_score / args.cycles
    print(f"\n  TRACKING: {tracking_score}/{args.cycles} cycles"
          f" ({track_pct:.0f}%) where ON > OFF")

    # === ONSET/RELEASE LATENCY ===
    print(f"\n  TRANSITION ANALYSIS (per-cycle):")

    onset_latencies = []
    release_latencies = []

    for cycle in range(args.cycles):
        cycle_start = cycle * cycle_time
        on_start = cycle_start
        off_start = on_start + args.on_time

        # Onset: first engaged window after ON
        on_windows = sorted(
            [w for w in windows if on_start <= w["t"] < on_start + args.on_time],
            key=lambda w: w["t"])
        for w in on_windows:
            if w["all_in"]:
                latency = w["t"] - on_start
                onset_latencies.append(latency)
                break

        # Release: first disengaged window after OFF
        off_windows = sorted(
            [w for w in windows if off_start <= w["t"] < off_start + args.off_time],
            key=lambda w: w["t"])
        for w in off_windows:
            if not w["all_in"]:
                latency = w["t"] - off_start
                release_latencies.append(latency)
                break

    if onset_latencies:
        print(f"    Onset latency (time to engage after ON):")
        print(f"      mean={np.mean(onset_latencies):.1f}s,"
              f" median={np.median(onset_latencies):.1f}s,"
              f" min={np.min(onset_latencies):.1f}s,"
              f" max={np.max(onset_latencies):.1f}s")
        print(f"      Responded in {len(onset_latencies)}/{args.cycles} cycles")

    if release_latencies:
        print(f"    Release latency (time to disengage after OFF):")
        print(f"      mean={np.mean(release_latencies):.1f}s,"
              f" median={np.median(release_latencies):.1f}s,"
              f" min={np.min(release_latencies):.1f}s,"
              f" max={np.max(release_latencies):.1f}s")
        print(f"      Released in {len(release_latencies)}/{args.cycles} cycles")

    # === TIME SERIES (compact) ===
    print(f"\n  TIME SERIES (every 2s, . = disengaged, # = engaged):")
    line = "  "
    for w in windows[::2]:
        if w["phase"] == "ON":
            line += "#" if w["all_in"] else "."
        else:
            line += "#" if w["all_in"] else " "
        if len(line) > 90:
            print(line)
            line = "  "
    if line.strip():
        print(line)
    print("  (# = engaged, . = ON+disengaged, space = OFF+disengaged)")

    # Save
    save = {
        "manifest": {
            "script": "xor_ping_test_v1.py",
            "version": "1.0",
            "timestamp": ts,
            "firmware": fw,
            "port": args.port,
            "lo_freq_hz": LO_FREQ,
            "hi_freq_hz": HI_FREQ,
            "diff_freq_hz": DIFF_FREQ,
            "drive_mode": "XOR two-tone TM 1, TD 100, M 3, K 0",
            "on_offsets": {"c1": ON_C1, "c2": ON_C2},
            "off_offsets": {"c1": 0, "c2": 0},
            "on_time_s": args.on_time,
            "off_time_s": args.off_time,
            "n_cycles": args.cycles,
            "window_s": WINDOW_S,
            "step_s": STEP_S,
            "note": "Ping test: call and response. Modulate offsets ON/OFF, "
                    "measure if engagement tracks the input.",
        },
        "noise_baseline": noise,
        "events": events,
        "windows": windows,
        "per_cycle": per_cycle,
        "stats": {
            "on_engaged": on_engaged,
            "on_total": len(on_wins),
            "on_pct": round(on_pct, 1),
            "off_engaged": off_engaged,
            "off_total": len(off_wins),
            "off_pct": round(off_pct, 1),
            "tracking_score": tracking_score,
            "tracking_pct": round(track_pct, 1),
            "onset_latencies": [round(x, 2) for x in onset_latencies],
            "release_latencies": [round(x, 2) for x in release_latencies],
        },
    }

    out = data_dir / "xor_ping_test_v1.json"
    with open(out, "w") as fh:
        json.dump(save, fh, indent=2, default=str)

    print(f"\n  Data: {data_dir}")
    print("=" * 78)


if __name__ == "__main__":
    main()
