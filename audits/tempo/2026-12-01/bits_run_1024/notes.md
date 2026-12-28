# TEM-12 — the "1024 bits in 870 s (1.18 bit/s)" run
Written 2026-12-01 (America/New_York). Lookup only. Nothing on the box repos or on DragonsEye (DE) was changed. Four read-only PowerShell calls were made on DE (search, JSON dump, script dump, hash/git state).

## Where it is
Not in any box clone, journal or index (searched: egt, egt_fresh, cm, cm2, cm3, conduit_*, packet_*, rig_*, scale_*, tonic_snapshot_work, tonic_journal.txt, lEGT_hunt/*; patterns 1024, 870, 1.18, bits/s, bps, throughput, payload). It is on DE only:

`C:\Users\<user>\egt_repo_rebuild\current_repo\code\teensy_ads1256\data\conduit_scaleup_1024_20261201_102620\conduit_scaleup_1024.json`
script: `...\code\teensy_ads1256\conduit_scaleup_1024.py`
(folder stamp is UTC: 05:26:20 EST on 2026-12-01; json last written 05:41:34 EST). Both files are **untracked** in git on DE (HEAD there is 5656e2f, 2026-11-29, not GitHub main 3e70d80).

## Verdict
- **1.18 b/s is 1024/869.79 restated.** `rate_bit_s = done/duration` (script L267; json L154) with `done` = loop count and N_BITS = 1024 set in the script (L24). Errors are not subtracted.
- **The bits were not all verified.** Against the seeded tx stream (RandomState(242), L180) the adaptive decoder had **29 errors (2.83%)**, the fixed-threshold decoder **84 errors (8.2%)**. Zero-error delivery of 1024 bits did not happen.
- Correct-bit rate (D): 995/869.79 = 1.144 b/s adaptive; 940/869.79 = 1.081 b/s fixed. Error-corrected information rate at that BER (BSC, D): 0.958 b/s adaptive, 0.695 b/s fixed.
- **Ceiling vs achieved (D):** configured 1/0.5 s = 2.0 b/s; with the per-bit sleeps 1.538 b/s; achieved 1.177 (58.9% of 2.0). The code's own sleeps predict 867.2 s against 869.79 s measured (0.3%), so elapsed time is set by the script constants, not by the channel.
- **No channel-off control** in this run or its two repeats; no per-bit raw data; no SNR or response timestamps logged.

## Measured vs configured
Measured (in the json): duration 869.79 s (host perf_counter), 29 / 84 errors, ON amplitude 1475 ± 244, OFF 2330 ± 99 (3-channel std, counts), margin −876 (overlap), threshold drift +181, 182.7 records/symbol. Derived from those: d′ = 4.59, z = 3.25, Gaussian-predicted BER 1.08% against 2.83% observed.
Configured/assumed: 1024 payload, 0.5 s symbol, 0.25 s settle, EMA α = 0.08, seed 242, pot step 20 (≈880 Ω by an assumed step×39+100), drive `TD 100, TM 1, M 3, K 0, T 15, L 5`. B_res 12.09776 fT, κ, r_opt = 2.5 and phase offsets are **not used** in this script (no `O` command is sent; "offsets: FREE" is a text label).

## Circular / back-solved flags
1. Rate = N / duration; N is configured. Pure restatement of two numbers.
2. Duration is dominated by `sleep()` constants (867.2 s predicted vs 869.8 measured).
3. "bits_completed" counts the loop, not verified bits.
4. Pot step 20 was picked as the "drift sweet spot" from an earlier pot sweep (json purpose, L3): tuned parameter, in-sample.
5. Thresholds come from a labelled ON/OFF calibration in the same session, then adapt; the polarity ("pulldown") comes from the calibration sign (L142).
6. Best of 3: the same script/seed/pot on 2026-11-30 (BER 35.1%, 1501 s) and 2026-12-01 10:03Z (BER 45.0%, 996 s, reported "1.03 b/s") failed. The reported run is the only one with BER under 5%. It used settle 0.25 instead of 0.5, and the script file was modified 18 s before launch. Cause of the change not shown.
7. `runtime_gap` (json L170) is a count amplitude difference, not seconds.
8. Pot resistance 880 Ω is a formula, not a measurement.
9. All errors (29 of 29, 84 of 84) fall on drive-ON bits (515 sent); 0 of 509 OFF bits. The ON distribution has a long upper tail (max 2881 vs OFF mean 2330). Errors are mostly isolated (2 adjacent pairs).

## Topology note (D)
Tx is a serial command to the same Teensy that drives c0/c1/c2 (`M 3` = all three) and the ADC reads the same three coils (script L20, L54–55, L86). The decoder asks whether the 3-channel std dropped when the drive was on. The data show that difference is real (p ≈ 1e-253 against chance), but with no control the script cannot say what causes it.

## Side findings for TEM-11 (on DE, not GitHub)
- The potentiometer code **does exist on DE**: `teensy_ads1256.ino` L65–90 (MCP41010, bit-banged SPI, CS pin 39, `pot_set`, serial command `R <step>`); `pot_fix_v1.py`, `conduit_pot_sweep_v1.py`, `firmware_patch_pot_quiet.diff`, `conduit_ook_speed_v1..v5`. None is in the GitHub clone I audited. TEM-11's "no pot code" holds for GitHub 3e70d80 only.
- Similar rate fields elsewhere (`conduit_ook_speed_v1`, 2026-11-30, box copy under tonic_snapshot_work/.../runs) also compute `rate_bit_s = n_bits/duration` with BER 9–42%, so a high "rate" with high BER is a recurring reporting pattern.

## Files
- `bits_run_1024.csv` (UTF-8 BOM, 56 rows)
- `analyze_run.py`, `analysis_out.json`, `analysis_out.txt` (derived numbers; error positions transcribed from the DE json dump)
- `make_csv.py`, `notes.md`
