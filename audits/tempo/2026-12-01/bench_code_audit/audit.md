# TEM-11 — Read-only audit of Brian's coil bench code
Written 2026-12-01 (America/New_York). Nothing in any repo was modified or committed.
Label key: **M** measured (from a capture file), **D** derived (computed by me from code constants, `derived_numbers.py/.out`), **A** asserted (a literal in code or a journal claim, not checked), **P** predicted, **F** fitted/calibrated. ✘ = unverified.

## 0. Baseline
| item | value |
|---|---|
| Fresh clone | `/workspace/egt_fresh` of github.com/freeemc2/EGT-Revolution-OS |
| HEAD = origin/main | `3e70d803992efb83ef98b3ace6fa71cbecc65b24`, 2026-11-27 18:02:47 -0500 (EST), "3D grid v1: sweep ALL THREE coil offsets" |
| Fetched | 2026-12-01 06:33 EST. Identical to the old local `/workspace/egt` (316 commits). **No newer commits on main.** |
| Other branches | `claude/channel-health-check` (2026-09-15, adds `channel_health.py`), `claude/disable-coil-hold-com8` (2026-09-15, `cr_supervisor.py`), `mesh/follow-inverse-amp-2026-11-14` (docs only). None touches the ADS1256 code; none mentions a pot. `Silicon_Breakthrough`, `coils/inverse-amplification-…`, `docs/egt-anchor-…`: no bench-path diff. |
| Pot search in all history | `git log --all -S MCP41010` and `git grep -i "mcp41\|wiper\|digipot\|potentiometer"` over every branch: **0 hits**. |
| `two_rocks_universe` | Separate repo AxionResonanceLabs/two_rocks_universe.py (local clone `/workspace/lEGT_hunt/AxionResonanceLabs_two_rocks_universe.py/`, HEAD 3788401, 2026-03-05). Not in EGT-Revolution-OS. File is literally named `two_rocks_universe py`. |
| "10C unit" | Read as **COM10**: the Teensy 4.1 + ADS1256 three-coil board (`CURRENT_COIL_FIRMWARE.md` L5, `teensy_ads1256.ino` header). ✘ if Brian meant something else. |

## 1. Coupling factor and B_res floor vs canon
Canon: B_res = 12.09776 fT, |C|² ≈ 6.7995, κ ≈ 0.637.

| quantity | where in code | how it gets its value |
|---|---|---|
| B_res = 12.09776 fT | `two_rocks_universe py` L72–76 | **F (circular).** `u_min = (12.09776/7)**0.25`, then prints `7*u_min**4` = 12.09776. The target goes in and comes out. |
| B_res formula | `code/lattice-refinement.py` L131–145 (`compute_B_res`: `sum(values**4)` over 7 cavity nodes); profile `C = a*u_min` L64, `u = C/r` L71 | **D identity, not a test.** x = index·a (L37), so u = C/|x| = u_min/|index| and `a` cancels. B_res = u_min⁴(1+6) = 7u_min⁴ for every a, including a/402. I ran a = 1, 1/402, 1e-3: all give 12.097760 (D). The "stable under refinement" claim (docstring L132–140) is an algebraic identity. No coil quantity enters. |
| B_res literal | `egt_counts_to_ft.py` L277 (`B_RES_FT = 12.09776`); `dragons-eye-controller.py` L5; `egt-kernel-v56_1.cpp` L18, L37; `cs_rb_verify.py` L97–99; `bootstrap-project.py` L227–296 | **A** hard-coded. |
| \|C\|² = 6.7995 | `balance/three_rocks/egt_account.py` L18 `C0_MAG2 = 6.7995` | **A** literal. D check: (1+2·2.5)e^(−2.5/3) squared = 6.799522, so the literal agrees to 4 dp. Used only as the normaliser `anchor_units` (L27–29). |
| \|C(r)\| function | `cr_voter.py` L55–58, `cr_coil_set.py` L29–31, `cr_coupled_tunnel.py` L67–68, `egt_account.py` L21–22 | Same (1+2r)e^(−r/3). **r_opt = 2.5 is preset** at `cr_coupled_tunnel.py` L62, `egt_account.py` L17; `two_rocks_universe py` L34 and L39 hard-code 2.5 beside a numeric check. λ differs by file: 1 (`cr_coil_set.py` L13), 0.001 (`two_rocks_universe py` L27). |
| κ ≈ 0.637 | `derive_triadic_force.py` L19 (literal 0.6370); `derive_geometry_spines.py` L13 (2/π) | **A** both. D: 2/π = 0.636620. The two files disagree by 0.06%. No bench script ever computes κ from a reading. |
| Coupling for a copper coil | `cr_coil_set.py` L84–99, L110 | Copper g = `copper_g` = 1.0 default, "bench-calibrated input", **not** from C(r). Matrix M_ij = g_i g_j cos(Δφ), diagonal g². Output is labelled PREDICTION (L136). |
| B_res in the bench pipeline | `egt_counts_to_ft.py` L280–298 | Only a detectability check: B_res/(K0/16) counts. D: **1.62e-6 counts** at 16 Hz, so 1 LSB equals 6.2e5 × B_res-equivalent. Nothing reads B_res from the coil. |
| Floor from the coil geometry | — | **Null.** No code derives B_res, κ or \|C\|² from the coil's turns, area, current or readings. |

## 2. ADS1256 acquisition path (COM10)
Source: `teensy_ads1256.ino` (v2, 431 lines), `WIRING.md`, `ads1256_capture.py`.

| parameter | value | cite |
|---|---|---|
| ADC | ADS1256 24-bit, one converter behind a mux, SPI mode 1 at 500 kHz | .ino L60–63 |
| Sampling rate | DRATE for `sps = 1000` → code 0xA1 (default) | .ino L76–83, L177; capture `--dr` default 1000, `ads1256_capture.py` L34 |
| PGA | 64 (code 6) | .ino L82, L74–75, L176; `ads1256_capture.py` L50 |
| Vref | 2.5 V onboard, a constant, never read back | .ino L72; WIRING.md L20 |
| LSB | D: (2·2.5/64)/2²⁴ = 4.6566 nV (code literal 4.657 nV, `egt_counts_to_ft.py` L34) | |
| Input buffer | **OFF.** STATUS = 0x04 (auto-cal on, BUFEN = 0) | .ino L174 |
| Auto-cal | on at init, `Z` = SELFCAL | .ino L174, L186, L338 |
| Channel map | c0 = AIN0−AIN1 (MUX 0x01), c1 = AIN2−AIN3 (0x23), c2 = AIN4−AIN5 (0x45); AIN6/7 spare. All differential. | .ino L71; WIRING.md L27–37; `ads1256_capture.py` L24–26 |
| Read order | per round, c0 → c1 → c2: WREG MUX, SYNC, WAKEUP, wait DRDY, RDATA | .ino L191–204, L261 |
| Round stamp | `t_us = micros()` taken **before** c0 is read | .ino L260 |
| Round rate | M: 3000 µs median per round (333.3 rounds/s) in `egt_bare_rest_20261115_110012` and `egt_forward_20261115_112023`. Consistent with 3 × 1 ms. | `derived_numbers.out` |

- **Anomaly (M, ✘ cause unknown).** `ads1256_belowfloor_20261114_103824` has a sidecar that says `data_rate_sps` 1000, but its median round is 500 µs (2000 rounds/s). Three conversions cannot fit in 500 µs at 1 kSPS. The sidecar value is the host's request (`ads1256_capture.py` L87), not a firmware read-back.
- **3-coil rig (c0, c1, c2).** `rig.json` L2–19 and `egt_account.py`: three identical "Quad" coils, 64 turns, 4 strands, 22 AWG, 65 ft/strand, 3.5 in former, 8.75 in winding. Drive pins 2, 3, 4 → 220 Ω (.ino L208; `rig.json` L24). Sense = a runner wire per coil into one differential pair.
- **DC resistances 0.5 / 0.4 / 0.3 Ω for c0/c1/c2: NULL.** Not in any code, config or JSON. The code uses one value for all three: `R_COIL_4P_OHM = 0.262` and `R_COIL_1S_OHM = 1.049` (`egt_counts_to_ft.py` L54–55; `em_account.json` L15, L26). These come from wire length × AWG 22 table (A, not measured). `rig.json` L46–48 has a shared-ground range 0.02–0.5 Ω, a different quantity. D: for R_series = 220 Ω the drive current changes by only 0.09% between 0.3 and 0.5 Ω, so the missing values do not matter for the drive. They would matter for any sense-side model that uses them.
- **42-turn single coil: no ADS1256 mapping in the repo (NULL).** The 42-turn OG coil is documented as COM8, pair-parallel drive on pin 3 → 220 Ω, runner → **internal ADC A0** (`cr_mesh/BASELINE_2026-08-29.md` L16; `teensy_sweep.ino` L164, 194, 448 use `analogReadContinuous`). The cm record puts it on pi5 `/dev/ttyACM0` (cm `data/coilset_era2_2026-10/README.md` L3, A). If it is now wired to an ADS1256 channel, nothing in the repo says which; `WIRING.md` maps only c0/c1/c2 of the three-coil set. The AD7606 capture JSON (`code/teensy_ad7606/data/ad7606_firstlook_3taps_20261012_061446.json` L41) says the three-coil set is "NOT the OG 42-turn coil".
- **Old rig, different ADC.** `rig.json` L29–39 and `read_bench.py` L8, L22 are the **internal 10-bit ADC**, 3.3 V, 3.2258 mV/count, fs 100 kHz, integration 200 ms, per-ADC gain fudge 3.10 / 3.05 / 2.62 (A, from `calib_clock.py`). Not the ADS1256 path.

## 3. Potentiometer
- **Null in code.** No pin, no SPI chip-select, no command, no calibration, no scaling, no ADC channel for a pot in anything at 3e70d80 or on any other branch. `teensy_ads1256.ino` `handle_line` (L297 on) has no pot command. Every drive-current calculation hard-codes 220 Ω: `egt_counts_to_ft.py` L53, L173, L186; `rig.json` L24; `em_account.py` L52.
- **Where the pot does appear (not code, A).** claude-memory `journal.md` L193–199 (tonic, 2026-11-28/29): an **MCP41010** digital pot (SPI, 10 kΩ, 256 steps, 0–255) on the **c0 drive (pin 4)**, "11 pot steps (10–255)", datasets `atten_sweep_v1_20261128_153747`, `atten_sweep_c0p90_…`, "pot changes current, not voltage at digital pin"; "0.83 mA threshold". None of those scripts or data dirs is in the repo (`data/` ends at 2026-11-27, 77 dirs).
- **So, plainly: the committed code does not account for the pot.** It is either uncommitted on the DragonsEye machine or in a separate local firmware. I did not read the user's computers (out of the stated scope; needs local-tool approval).
- Consequence (D): with the pot in series, the 220 Ω in every I-drive formula is wrong by up to the pot's resistance. That affects any current-referenced conversion on c0 only.

## 4. Readings below B_res
There is **no handling of the B_res floor at all** (no clip to B_res, no floor value, no abs, no log of a reading in B_res units). What exists:

| mechanism | cite | effect |
|---|---|---|
| Firmware lock-in outputs `mag` and `phi` unconditioned | .ino L279–295 | Any magnitude passes, including noise. |
| Magnitude gate `LIVE = 0.009` | `read_bench.py` L19, L73, L126; `fft_bench.py` L16, L63; `ask_rungs_decode.py` L15, L23; `ping_followers.py` L88 | Samples ≤ 0.009 are **dropped**. Units are the old 10-bit lock-in magnitude (rig.json noise floor 0.003 counts, L52, A). Not a B_res value. |
| SNR gate `--snr 5` | `ad7606_realized_phase.py` L91, L130–137 | A window's phase is trusted only if A/(sd·√(2/W)) ≥ 5. Failing windows are **excluded** (`uninformative`, L144). Sub-floor windows vanish from the rung occupancy, which is selection. |
| Engagement threshold 50 counts | `xor_amp_sweep_v1.py` L43, L178; `xor_mirror_test_v2.py` L41, L106 | on/off cut. |
| `phase_force_roundrobin_v1.py` L240 | 10% of max amp, else 10 counts | arbitrary relative cut. |
| `freq_sweep_fine_v1.py` L107, L215 | `R > 0.001` circular-variance guard; `noise_amp > 0.1` | guards, no floor. |
| B_res vs noise | `egt_counts_to_ft.py` L280–298 | Says B_res is ~1e6+ below the ADC noise floor (M noise from capture; B_res in counts is D). |

CURRENT_COIL_FIRMWARE.md L21, L53 says "a low read is the floor arriving". The code has no way to tell a floor arrival from noise or a dead channel.

## 5. Phase offsets: locked 90° vs free
- **Firmware (the actual drive).** Per-coil offset `coilOff[k]` set by `O k deg`, added to a strand phase (.ino L221). `M 3` adds a stagger `strandOff[k] = −u·k`, u = 2π/3 (L232–235). Offsets are free serial parameters; **nothing in firmware sums them or constrains the sum.** With M 3 and O = 0, the staggers are 0, −120°, −240°: sum −360° ≡ 0 (D), not 90°. Drive is a 50% square wave (L223), so the "phase" is that of the fundamental only.
- **Scans.** `grid_3d_v1.py` L33 sweeps c0, c1, c2 independently over −180…+180 in 90° steps (5 points each, 125 total). No sum constraint. D: −180 and +180 are the same phase, so only 4 distinct values per axis, 64 distinct points; 61 repeats.
- **A sum IS computed but not enforced.** Σψ = Σ phases mod 360 → 22.5° rung: `cr_coil_set.py` L120–122; `ad7606_realized_phase.py` L81–82, L139–141; `cr_coupled_tunnel.py` L483–487, L546–554; `cr_tunnel.py` L35, L74; `cr_lattice_api.py` L750–761. These bin the sum on the π/8 ladder; none compares it to 90°. **Null: no code enforces or assumes the three offsets sum to 90°.**
- **Where 90 survives.**
  - Ladder origin: `cr_tree.py` L36–38 `RUNG_ORIGIN_DEG = 90.0`, but `cr_voter.py` L53 `= 0.0`. The two modules disagree. Rung indices differ by 4 (90 = 4 × 22.5). FIX.
  - `cr_voter.py` L83 docstring still says "phi = 90 + 22.5*k" while its code at L90 uses origin 0 (and L50–51 say "90 is GONE").
  - `cr_next_vote17.py` L21, L61 and `cr_next_vote25.py` L87 use `(phase − 90) mod 22.5`. Equivalent to origin 0 mod 22.5, but the 90 is a leftover.
  - `rig.json` L35: "in-phase-with-drive reads 90° by construction" (old rig lock-in convention).
  - **Locked target:** `cr_sweep_bridge.py` L24 `TARGET_DEG = 314.2969` (N=415 "park", φ = 90 + 22.5k); `cr_supervisor.py` L87–91 servo to it. This is a locked phase, old COM8 path. Brian's ruling 2026-09-17 (egt_account.py L44) drops the N=415 rule for the Quads.
- **Withdrawn slaving e^(iπr/5) is still live:**
  - `cr_phone_node.py` L11: "Canon C(r) = (1+2r)e^(-r/3)e^(i pi r/5), phi(r_opt=2.5)=pi/2" (confirmed).
  - `cr_scale_limit.py` L23 (`np.exp(1j*(pi*r/5))`) and L13 (πr/4).
  - `egt_account.py` L24–25 default `form="pi_r_5"`, used in `anchor_units` L29 and the pair table L52–55; header L9–10 cites it as "mesh code phase form".
  - `two_rocks_universe py` L27 uses e^(iπr/4), a third form.
  - `cr_voter.py` L45–52 correctly says phi is free.
- **Σψ is not reference-invariant (D, interpretation).** `ad7606_realized_phase.py` L59, L129 reference each phase to the window start, not to the drive. Adding a common reference offset θ to all three phases moves Σ by 3θ, so rung occupancy of Σ depends on an arbitrary reference. The firmware lock-in (.ino L273, L286–287) uses the drive's own accumulator, so differences are meaningful, but Σ still carries 3× any common lag.
- **Instrument skew inside Σψ (D from M).** Reads are sequential at 1 ms per channel (round 3000 µs, M). At 16 Hz that is 5.76°/channel; c1 and c2 trail c0 by 5.76° and 11.52°, and Σ is shifted by 17.28° ≈ 0.77 rung. `grid_3d_v1.py` L99–108 and the host lock-ins use the same `t_us` (stamped before c0, .ino L260) for all three channels, so this skew is uncorrected. WIRING.md L51–56 notes the skew but no code removes it.

## 6. Smuggled standard-physics assumptions (file:line)
**Clock / time base**
- `teensy_ads1256.ino` L209 `FS = 100000` and L237 `dphi = 2πf/FS`, L238 `tick.begin(isr, 1e6/FS)`: assumes an ideal 10 µs IntervalTimer tick, so the drive frequency and all phases are taken from the CPU crystal. The ADC runs on its own 7.68 MHz clock (L62). Two clocks, no cross-check.
- `.ino` L260, L263 `t_us = micros()`, one stamp per round, before the 3 conversions. L280 same for lock-in packets.
- `ads1256_capture.py` L76 `wall_us = time.time_ns()//1000`: host receive time, includes USB/serial latency and buffering.
- `grid_3d_v1.py` L99–103 lock-in reference `cos(2π f t_us/1e6)`: an ideal sinusoid at integer Hz on the Teensy µs clock, not on the drive's phase. L73 window length is set by the host wall clock, so cycle counts are not exact (leakage). L101 mean detrend, L104–105 rectangular window.
- `ad7606_realized_phase.py` L62 phase = 2πf·k/fs with **sample index k**; L89 default `--fs 1000`; L105 window = 1.0 s × fs. For the ADS1256 board the round rate is 333.3/s (M), not 1000. The documented command in `CURRENT_COIL_FIRMWARE.md` L10 passes only `--base 16`. This is a real bug (see FIX 1).
- `egt_counts_to_ft.py` L213–214 fs = 1/mean(diff t_us). M: mean-dt rate vs median-dt rate: 312.8 vs 333.3 rounds/s in `egt_forward_20261115_112023` (6.2% apart), 331.3 vs 333.3 in `egt_bare_rest_20261115_110012`. The mean is dragged by gaps.
- `read_bench.py` L55 and `fft_bench.py` L64 use packet time `r["t"]` (host).

**Sampling windows / averaging**
- `.ino` L298 `IW` 50–60000 ms lock-in integration (default `li_window_ms`), accumulate by sample count (L274–276), not by whole drive cycles.
- `rig.json` L34 integ 200 ms. `grid_3d_v1.py` L20–21 20 s + 5 s settle. `ad7606_realized_phase.py` L90 1 s windows.
- `read_bench.py` L20 and `fft_bench.py` L17 `DROP = 2` packets after each command.

**FFT / spectral**
- `egt_counts_to_ft.py` L84–92 `spectral_amplitude`: mean detrend (L84), **rectangular window** (no taper), peak picked in ±2 bins (L87–91), amplitude = |X|/N·2.
- `egt_counts_to_ft.py` L260–261 PSD = std/√(fs/2), white-noise, Nyquist bandwidth.
- `egt_counts_to_ft.py` L289–297 SNR ∝ √(T·BW): assumes white Gaussian noise averaging.
- `fft_bench.py` L72 mean detrend; L122–126 FAP = Scargle exponential false-alarm formula (Gaussian white noise); L139–149 log-spaced grid from 10 s to 7200 s periods.
- `egt_60hz_sanity.py` L47, L255 `abs(rfft(seg))` with no window.

**Filters assuming a rate**
- ADS1256 on-chip sinc filter at DRATE (.ino L76–80, L177): fixed digital filter, group delay ≈ 1 conversion, never modelled. Firmware lock-in reads the drive phase after the conversion completes (L272–273), so every sample is credited with the phase at read time, not mid-conversion.
- `egt_counts_to_ft.py` L260 treats noise as flat to Nyquist.

**Detrending / averaging**
- Mean subtraction before every lock-in/FFT: `grid_3d_v1.py` L101, `ad7606_realized_phase.py` L127–128, `egt_counts_to_ft.py` L84, `fft_bench.py` L72.
- Lock-in noise estimate sd·√(2/W) (`ad7606_realized_phase.py` L131) assumes white noise.

**Unit conversions**
- `egt_counts_to_ft.py` L142 / `K0`: counts → fT through Faraday induction. D: K0 = LSB·1e15/(2πA_bore) = 1.194e8 fT·Hz/count (μ0, N, L, M cancel algebraically; the code writes them out, L49, L142). So 7.46 nT/count at 16 Hz, 1.99 nT/count at 60 Hz (D). It assumes (a) the runner senses an EMF from a field B(t) sinusoidal at f, (b) a full-bore single-loop flux, (c) flat-space induction. The fT figure inherits those.
- `egt_counts_to_ft.py` L53–55, L173, L186 `I = 3.3/(220+R)`: DC Ohm's law for a square drive, ignoring pin Z (20–60 Ω, `rig.json` L25), reactance, and the pot.
- `rig.json` L22 fundamental = (4/π)·1.65 V: Fourier fundamental of a square wave.
- `egt_account.py` L28–29 amplitude ratio |C|²/6.7995 and phase offset in π/8 units: a normalisation to a literal.
- `derive_geometry_spines.py` L13, `lattice-refinement.py` L131 etc.: u in arbitrary lattice units, "fT" assigned by calibration only (`two_rocks_universe py` L72–76).
- `egt_account.py` L17, L33–36, L46–48: r_opt = 2.5 preset; coil built "at" L/D = 2.5 (8.75/3.5 = 2.5, D), r = cc spacing/OD.

## 7. Minimal cleanup plan
| # | item | label |
|---|---|---|
| 1 | `ad7606_realized_phase.py` L62, L89, L105: take time from `t_us` (or fix fs to the measured round rate) instead of sample index and default 1000. Today the documented ADS1256 command (`CURRENT_COIL_FIRMWARE.md` L10) runs at the wrong fs. | FIX |
| 2 | Fix fs estimate: use median dt (or `t_us` directly) in `egt_counts_to_ft.py` L213, not mean (6% off in one capture, M). | FIX |
| 3 | `ads1256_capture.py` L87: log the firmware header's actual sps/pga/DRATE instead of the requested `--dr`. Explain `ads1256_belowfloor_20261114_103824` (500 µs rounds under a "1000 SPS" sidecar). | FIX |
| 4 | Add the pot to the repo: firmware command, SPI CS pin, step→ohm calibration, and log the pot code in every capture header. Replace the hard-coded 220 Ω in the I-drive formulas (`egt_counts_to_ft.py` L53, L173, L186) with 220 + R_pot(code). Commit the `atten_sweep_*` scripts and data. | FIX |
| 5 | Remove the stale/withdrawn e^(iπr/5): `cr_phone_node.py` L11, `cr_scale_limit.py` L23, `egt_account.py` L24–25 and header L9–10 (default form), `two_rocks_universe py` L27. | FIX |
| 6 | Make `RUNG_ORIGIN_DEG` consistent: `cr_tree.py` L38 (90) vs `cr_voter.py` L53 (0); fix the `cr_voter.py` L83 docstring. | FIX |
| 7 | `grid_3d_v1.py` L33: −180 and +180 are duplicates (61 of 125 points repeat). Use −135…+180 or drop one end. | FIX |
| 8 | Phase read-out: reference phases to the drive accumulator (use the firmware `ph` field, .ino L265, or the `Y` lock-in) rather than window start / ideal wall clock (`grid_3d_v1.py` L99–108, `ad7606_realized_phase.py` L59, L129). Correct or report the 1 ms/channel skew (5.76°/channel at 16 Hz, D). | FIX |
| 9 | Remove the committed plaintext Redis credential at `cr_phone_node.py` L20 (value not repeated here) and rotate it. Out of scope for the physics but found while reading. | FIX |
| 10 | Floor handling: decide what a reading below B_res means in code. Options: report as "below floor" with the noise-limited bound, never drop. The gates `LIVE`, `--snr 5`, `ENGAGE_THRESHOLD` currently discard these silently (§4). | INTERPRETATION |
| 11 | B_res: decide if 12.09776 fT is an input (then say so in the code) or an output (then derive it from a coil quantity). Today `two_rocks_universe py` L72–76 and `lattice-refinement.py` L131–145 are circular/identity (§1). Also decide κ: 0.6370 vs 2/π (0.63662). | INTERPRETATION |
| 12 | Σψ: decide if the sum-of-three-phases rung is a meaningful observable. It depends on the reference (+3θ) and the readout skew, and no code enforces 90° (§5). Also decide whether the scans should be relative to the M 3 stagger (they are: .ino L221, L234). | INTERPRETATION |
| 13 | Counts → fT: K0 is single-loop Faraday and carries the standard-EM frame. Decide whether to keep an fT axis, or report counts and the canon ratio only. | INTERPRETATION |
| 14 | Windowing / detrend: decide whether the rectangular window + mean detrend + integer-Hz grid is acceptable, or use whole-cycle windows locked to the drive. The ADS1256 sinc lag (~1 conversion) also needs a decision. | INTERPRETATION |
| 15 | r_opt = 2.5 preset (`egt_account.py` L17; coil built at L/D = 2.5): decide whether r is an input or is to be found (cf. Brian 2026-11-28). | INTERPRETATION |

## 8. Nulls (stated plainly)
- No newer commits than 3e70d80 on main; no branch touches the ADS1256 code.
- No potentiometer code, pin, calibration, scaling or channel anywhere in the repo (all branches, all history).
- No 0.5 / 0.4 / 0.3 Ω DC resistances anywhere; code has 0.262 / 1.049 Ω (A, computed from wire length).
- No ADS1256 channel mapping for the 42-turn single coil; it is documented on COM8 internal ADC A0 (and, per cm, on pi5).
- No code that derives B_res, κ or |C|² from a coil measurement.
- No code that enforces or assumes the three offsets sum to 90°.
- No handling of readings below B_res (no clip/floor/abs/log in B_res units).
- ✘ Not checked: DragonsEye local files (where the pot code probably is); the `Y`/`y` firmware lock-in path against captures; why the 2026-11-14 below-floor capture ran at 500 µs/round.

Files: `audit.md`, `derived_numbers.py`, `derived_numbers.out` in this folder.
