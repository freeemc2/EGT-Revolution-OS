#!/usr/bin/env python3
"""conduit_std_1024.py — 1024-bit OOK conduit, STANDARD drive (L 16, T 20).

Hard gate compliant (identity_tonic.md, 2026-12-02):
  - Standard two-tone: x, O 0 0, O 1 0, O 2 0, TD 100, T 20, TM 1, M 3, K 0, L 16
  - Metadata built from commands actually sent (point 5)
  - Per-channel std reported alongside 3ch average (point 8)
  - Pot step 20 (~880 ohm), seed 242, 0.25s settle

Based on conduit_scaleup_1024.py but with standard drive (L 5/T 15 is NOT standard).
"""
import json, time, sys
from pathlib import Path
from datetime import datetime, timezone
import numpy as np

try:
    import serial
except ImportError:
    sys.exit("pip install pyserial")

PORT = "COM10"
BAUD = 115200

INIT_CMDS = ["x", "O 0 0", "O 1 0", "O 2 0"]
DRIVE_CMDS = ["TD 100", "TM 1", "M 3", "K 0", "T 20", "L 16"]
BENCH_NOTE = "c1/c2: 220R, c0: pot step 20 (~880R). ALL shielded+grounded, 6in semi-triangle."
POT_STEP = 20

N_BITS = 1024
SYM_T = 0.5
SETTLE_S = 0.25
CAL_SYMBOLS = 32
CAL_SYM_T = 0.5
ALPHA = 0.08
SEED = 242
SAVE_EVERY = 128


def cmd(ser, c, wait=0.3):
    ser.write((c + "\n").encode())
    time.sleep(wait)
    return ser.read(ser.in_waiting or 1).decode(errors="replace").strip()


def stop_stream(ser):
    ser.write(b"g\n")
    time.sleep(0.08)
    ser.read(ser.in_waiting)


def start_stream(ser):
    ser.reset_input_buffer()
    ser.write(b"G\n")
    time.sleep(0.05)


def toggle_drive(ser, on):
    if on:
        for c in DRIVE_CMDS:
            ser.write((c + "\n").encode())
        time.sleep(0.2)
        ser.read(ser.in_waiting)
    else:
        ser.write(b"x\n")
        time.sleep(0.1)
        ser.read(ser.in_waiting)


def capture(ser, seconds):
    recs = []
    t_end = time.perf_counter() + seconds
    while time.perf_counter() < t_end:
        if ser.in_waiting:
            raw = ser.readline()
            if not raw:
                continue
            line = raw.decode(errors="replace").strip()
            if line.startswith('{"t_us"'):
                try:
                    recs.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
        else:
            time.sleep(0.0002)
    return recs


def amp_3ch_std(recs):
    if len(recs) < 5:
        return 0.0
    ch = np.array([r["ch"] for r in recs], dtype=np.float64)
    n_ch = min(3, ch.shape[1])
    return float(np.mean([np.std(ch[:, c]) for c in range(n_ch)]))


def per_ch_std(recs):
    if len(recs) < 5:
        return {}
    ch = np.array([r["ch"] for r in recs], dtype=np.float64)
    n_ch = min(3, ch.shape[1])
    return {f"c{c}": float(np.std(ch[:, c])) for c in range(n_ch)}


def per_symbol_calibrate(ser, n_symbols, sym_t):
    on_amps, off_amps = [], []
    on_per_ch, off_per_ch = [], []
    for state_on, amp_list, pch_list in [
        (False, off_amps, off_per_ch), (True, on_amps, on_per_ch)
    ]:
        toggle_drive(ser, state_on)
        time.sleep(SETTLE_S)
        for _ in range(n_symbols):
            start_stream(ser)
            time.sleep(0.02)
            recs = capture(ser, sym_t)
            stop_stream(ser)
            amp_list.append(amp_3ch_std(recs))
            pch_list.append(per_ch_std(recs))
    cmd(ser, "x", 0.3)
    return np.array(on_amps), np.array(off_amps), on_per_ch, off_per_ch


def save_json(outfile, data):
    with open(outfile, "w") as f:
        json.dump(data, f, indent=1)


def main():
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    data_dir = Path(__file__).parent / "data" / f"conduit_std_1024_{ts}"
    data_dir.mkdir(parents=True, exist_ok=True)
    outfile = data_dir / "conduit_std_1024.json"

    all_cmds_sent = []

    print(flush=True)
    print("=" * 70, flush=True)
    print("  CONDUIT STD 1024 — Standard Drive (L 16, T 20)", flush=True)
    print(f"  Bench: {BENCH_NOTE}", flush=True)
    print(f"  Init: {' / '.join(INIT_CMDS)}", flush=True)
    print(f"  Drive: {' / '.join(DRIVE_CMDS)}", flush=True)
    print(f"  Pot step: {POT_STEP} (~{POT_STEP * 39 + 100} ohm)", flush=True)
    print(f"  Bits: {N_BITS} @ {SYM_T*1000:.0f}ms  |  Save every {SAVE_EVERY}", flush=True)
    print(f"  EMA alpha: {ALPHA}  |  Settle: {SETTLE_S}s", flush=True)
    print("=" * 70, flush=True)

    ser = serial.Serial(PORT, BAUD, timeout=1, write_timeout=5)
    time.sleep(0.5)
    fw = cmd(ser, "P", 0.5)
    print(f"\n  Firmware: {fw}", flush=True)

    # Init: stop + zero offsets (gate point 1)
    for c in INIT_CMDS:
        resp = cmd(ser, c, 0.3)
        all_cmds_sent.append({"cmd": c, "resp": resp})
        print(f"  Init: {c} -> {resp}", flush=True)

    # Set pot
    resp = cmd(ser, f"R {POT_STEP}", 0.3)
    all_cmds_sent.append({"cmd": f"R {POT_STEP}", "resp": resp})
    print(f"  Pot: {resp}", flush=True)

    # Calibrate
    print(f"\n  Calibrating ({CAL_SYMBOLS} sym x {CAL_SYM_T}s)...", flush=True)
    on_amps, off_amps, on_pch, off_pch = per_symbol_calibrate(
        ser, CAL_SYMBOLS, CAL_SYM_T
    )
    on_mean = float(np.mean(on_amps))
    off_mean = float(np.mean(off_amps))
    on_std = float(np.std(on_amps))
    off_std = float(np.std(off_amps))
    pulldown = on_mean < off_mean
    gap = abs(off_mean - on_mean)
    ratio = off_mean / on_mean if on_mean > 0 else 0

    print(f"  ON:  {on_mean:.0f} +/- {on_std:.0f}  "
          f"[{np.min(on_amps):.0f}, {np.max(on_amps):.0f}]", flush=True)
    print(f"  OFF: {off_mean:.0f} +/- {off_std:.0f}  "
          f"[{np.min(off_amps):.0f}, {np.max(off_amps):.0f}]", flush=True)
    print(f"  Gap: {gap:.0f}  Ratio: {ratio:.2f}x  Pulldown: {pulldown}", flush=True)

    # Per-channel cal report (gate point 8)
    for label, pch_list in [("ON", on_pch), ("OFF", off_pch)]:
        if pch_list:
            avg = {}
            for d in pch_list:
                for k, v in d.items():
                    avg.setdefault(k, []).append(v)
            parts = [f"{k}={np.mean(vs):.0f}" for k, vs in sorted(avg.items())]
            print(f"  {label} per-ch: {', '.join(parts)}", flush=True)

    cal = {
        "on_mean": on_mean, "off_mean": off_mean,
        "on_std": on_std, "off_std": off_std,
        "gap": gap, "ratio": ratio, "pulldown": pulldown,
    }

    # Build drive_params from actual commands (gate point 5)
    drive_str = " / ".join(INIT_CMDS + DRIVE_CMDS)

    out = {
        "experiment": "conduit_std_1024",
        "purpose": "1024-bit OOK conduit with STANDARD two-tone drive (L 16, T 20)",
        "gate": "identity_tonic.md HARD GATE 2026-12-02",
        "timestamp": ts,
        "firmware": fw,
        "firmware_note": "teensy_ads1256.ino has uncommitted +60-line patch from Nov 30 (gate point 3)",
        "pot_step": POT_STEP,
        "pot_ohm_approx": POT_STEP * 39 + 100,
        "init_cmds": INIT_CMDS,
        "drive_cmds": DRIVE_CMDS,
        "drive_params": drive_str,
        "offsets": " / ".join(c for c in INIT_CMDS if c.startswith("O ")),
        "bench": BENCH_NOTE,
        "symbol_time_s": SYM_T,
        "settle_s": SETTLE_S,
        "alpha": ALPHA,
        "n_bits": N_BITS,
        "seed": SEED,
        "detection": "amp_3ch_std (mean of per-channel std)",
        "calibration": cal,
        "cmds_sent_at_init": all_cmds_sent,
        "status": "running",
        "bits_completed": 0,
        "result": None,
    }
    save_json(outfile, out)

    # Generate bits
    rng = np.random.RandomState(SEED)
    bits = rng.randint(0, 2, size=N_BITS).tolist()

    # Run OOK
    print(f"\n  Running {N_BITS} bits...", flush=True)
    state = -1
    errors_adapt = 0
    err_pos_adapt = []
    amp_on, amp_off = [], []
    threshold_history = []
    recs_counts = []
    per_ch_on, per_ch_off = [], []

    on_est = on_mean
    off_est = off_mean
    fixed_thresh = (on_mean + off_mean) / 2
    errors_fixed = 0
    err_pos_fixed = []

    t0 = time.perf_counter()

    try:
        for i in range(N_BITS):
            bit = bits[i]
            if bit != state:
                toggle_drive(ser, bit == 1)
                time.sleep(SETTLE_S)
                state = bit
            start_stream(ser)
            time.sleep(0.02)
            recs = capture(ser, SYM_T)
            stop_stream(ser)
            recs_counts.append(len(recs))

            amp = amp_3ch_std(recs)
            pch = per_ch_std(recs)
            threshold = (on_est + off_est) / 2
            threshold_history.append(threshold)

            decoded = (1 if amp < threshold else 0) if pulldown else (1 if amp > threshold else 0)
            if bit == 1:
                amp_on.append(amp)
                per_ch_on.append(pch)
            else:
                amp_off.append(amp)
                per_ch_off.append(pch)

            if decoded != bit:
                errors_adapt += 1
                err_pos_adapt.append(i)

            fixed_dec = (1 if amp < fixed_thresh else 0) if pulldown else (1 if amp > fixed_thresh else 0)
            if fixed_dec != bit:
                errors_fixed += 1
                err_pos_fixed.append(i)

            cur_gap = abs(off_est - on_est)
            if decoded == 1:
                if abs(amp - on_est) < cur_gap:
                    on_est = ALPHA * amp + (1 - ALPHA) * on_est
            else:
                if abs(amp - off_est) < cur_gap:
                    off_est = ALPHA * amp + (1 - ALPHA) * off_est

            done = i + 1
            if done % SAVE_EVERY == 0:
                pct = done / N_BITS * 100
                ber_so_far = errors_adapt / done
                print(f"  [{done}/{N_BITS}] ({pct:.0f}%) adaptive BER: "
                      f"{ber_so_far:.1%} ({errors_adapt}/{done})", flush=True)
                out["bits_completed"] = done
                out["status"] = "running"
                save_json(outfile, out)

    except Exception as e:
        print(f"\n  !!! CRASH at bit {len(amp_on)+len(amp_off)}: {e}", flush=True)
        out["status"] = "crashed"
        out["crash_error"] = str(e)

    duration = time.perf_counter() - t0
    done = len(amp_on) + len(amp_off)

    # Per-channel summary (gate point 8)
    def ch_summary(pch_list):
        if not pch_list:
            return {}
        agg = {}
        for d in pch_list:
            for k, v in d.items():
                agg.setdefault(k, []).append(v)
        return {k: {"mean": float(np.mean(vs)), "std": float(np.std(vs)),
                     "min": float(min(vs)), "max": float(max(vs))}
                for k, vs in sorted(agg.items())}

    r = {
        "symbol_time_s": SYM_T,
        "n_bits": N_BITS,
        "bits_completed": done,
        "seed": SEED,
        "adaptive_ber": float(errors_adapt / done) if done > 0 else None,
        "adaptive_errors": errors_adapt,
        "adaptive_err_positions": err_pos_adapt,
        "fixed_ber": float(errors_fixed / done) if done > 0 else None,
        "fixed_errors": errors_fixed,
        "fixed_err_positions": err_pos_fixed,
        "duration_s": float(duration),
        "rate_bit_s": float(done / duration) if duration > 0 else 0,
        "pulldown": pulldown,
        "settle_s": SETTLE_S,
        "alpha": ALPHA,
        "mean_recs_per_sym": float(np.mean(recs_counts)) if recs_counts else 0,
        "threshold_start": float(threshold_history[0]) if threshold_history else 0,
        "threshold_end": float(threshold_history[-1]) if threshold_history else 0,
        "threshold_drift": float(threshold_history[-1] - threshold_history[0]) if len(threshold_history) > 1 else 0,
        "per_ch_on": ch_summary(per_ch_on),
        "per_ch_off": ch_summary(per_ch_off),
    }
    if amp_on:
        r.update({"amp_on_mean": float(np.mean(amp_on)), "amp_on_std": float(np.std(amp_on)),
                   "amp_on_min": float(min(amp_on)), "amp_on_max": float(max(amp_on))})
    if amp_off:
        r.update({"amp_off_mean": float(np.mean(amp_off)), "amp_off_std": float(np.std(amp_off)),
                   "amp_off_min": float(min(amp_off)), "amp_off_max": float(max(amp_off))})
    if amp_on and amp_off:
        r["runtime_gap"] = float(np.mean(amp_off) - np.mean(amp_on)) if pulldown else float(np.mean(amp_on) - np.mean(amp_off))
        r["margin"] = float(min(amp_off) - max(amp_on)) if pulldown else float(min(amp_on) - max(amp_off))

    if "status" not in out or out["status"] != "crashed":
        out["status"] = "complete"
    out["bits_completed"] = done
    out["result"] = r
    save_json(outfile, out)

    # Print results
    a_s = "CLEAN" if r["adaptive_ber"] == 0 else f"BER {r['adaptive_ber']:.1%}"
    f_s = "CLEAN" if r["fixed_ber"] == 0 else f"BER {r['fixed_ber']:.1%}"
    drift = r["threshold_drift"]
    rt_gap = r.get("runtime_gap", 0)
    margin = r.get("margin", 0)

    print(f"\n  {'='*60}", flush=True)
    print(f"  RESULT: {done}/{N_BITS} bits completed ({out['status']})", flush=True)
    print(f"  {'='*60}", flush=True)
    print(f"  Adaptive: {a_s} ({r['adaptive_errors']}/{done})", flush=True)
    print(f"  Fixed:    {f_s} ({r['fixed_errors']}/{done})", flush=True)
    print(f"  Drift: {drift:+.0f}  Runtime gap: {rt_gap:.0f}  Margin: {margin:.0f}", flush=True)
    if r.get("amp_on_std"):
        print(f"  ON (3ch):  {r['amp_on_mean']:.0f} +/- {r['amp_on_std']:.0f}  "
              f"[{r['amp_on_min']:.0f}, {r['amp_on_max']:.0f}]", flush=True)
    if r.get("amp_off_std"):
        print(f"  OFF (3ch): {r['amp_off_mean']:.0f} +/- {r['amp_off_std']:.0f}  "
              f"[{r['amp_off_min']:.0f}, {r['amp_off_max']:.0f}]", flush=True)

    # Per-channel breakdown (gate point 8)
    print(f"\n  Per-channel breakdown:", flush=True)
    for label, summary in [("ON", r["per_ch_on"]), ("OFF", r["per_ch_off"])]:
        parts = [f"{k}={v['mean']:.0f}±{v['std']:.0f}" for k, v in sorted(summary.items())]
        print(f"    {label}: {', '.join(parts)}", flush=True)

    print(f"  Duration: {duration:.0f}s  ({r['rate_bit_s']:.2f} bit/s)", flush=True)

    try:
        cmd(ser, "x", 0.3)
        ser.close()
    except Exception:
        pass

    print(f"\n  Saved: {outfile}", flush=True)
    print(flush=True)


if __name__ == "__main__":
    main()
