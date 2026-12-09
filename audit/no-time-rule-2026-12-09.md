# Audit protocol — No-time rule, round 2 (t94u, 2026-12-09)

**Supersedes** `protocol/no_time_rule_2026-12-09.md` (commit 52fd263, SHA-256 `fb746c0e429b993a9c386579e26a127e930822a16ec530d1ac94092af8c3c7ac`). That file is left unedited as the round-1 record. Where the two disagree, this file governs.

Labels: **[derived]** = follows by stated math from stated inputs; **[supplied]** = given input (definition, published or measured value, canon text); **[asserted]** = stated without derivation, or a stated choice. Data results are labeled measured / predicted / fitted.

## 0. Seals
| Item | Value |
|---|---|
| Rules seal (round 2) | SEALED_RULES.md (box: /workspace/egt_audit/no_time_strip/round2/), SHA-256 `a494e738798b336840d3640b76c26ce21a137e36d3422b0676c261eea87094fc`, sealed 2026-12-09 06:00:21 EST, before any file was read |
| Repo base | freeemc2/EGT-Revolution-OS `61b7f1e` |
| Round-1 rules seal | `26b4676bd2a5f9688c9c9ab666743f4de04f72218cde38c90689276aadb55a2a` (05:49:44 EST) |
| Compute | box round2/compute_r2.py → compute_r2_out.txt |

## 1. Superseding rule (t94u, verbatim)
"whenever 'time' or 'speed of light' or 'c' appears in any derivation, file, or equation, strip it to its core postulate first — time is a chosen reference count, c is a ratio of two completion counts — then rebuild from counts only. No time factor, no c, no velocity dimension survives into any final expression. This applies to the 237 flagged files with time inputs, the CMB draft, the horizon file, the cosmology findings, the G-form, and every future derivation. Seal before reading any file. Label every claim derived/supplied/asserted. Push sequential commits: protocol file no-time-rule-2026-12-09 under the audit folder first, then the stripped rebuilds of CMB, horizon, cosmology findings, and c-two. Report hashes when each lands."

## 2. Core postulates (stated once)
- **Time [supplied: rule].** A chosen reference count. The SI reference is the cesium crossing: the second is defined as 9 192 631 770 cesium crossings [supplied: SI 2019 definition]. Any "per second" is "per 9 192 631 770 cesium completions".
- **c [supplied: rule].** A ratio of two completion counts: c ≡ N_m / N_Cs = (traversals of the meter reference completed by a light signal) / (cesium crossings completed over the same span). By SI definition N_m/N_Cs = 299 792 458 / 9 192 631 770 = 0.0326122557, equivalently N_Cs/N_m = 30.6633189885 cesium completions per meter-reference completion [derived: exact arithmetic on two definitions]. **This number is a unit definition, not a final expression.** It fixes the meter from the cesium count and carries no measured content.
- **Velocity.** Any velocity is (length-reference completions)/(cesium completions). It survives only as a ratio against another such ratio (e.g. v/c), where the cesium count and the meter both cancel [derived].
- **Consequence for SI-derived constants [derived].** The meter is defined through c, the kilogram through h, m and s, the kelvin through k_B. A quantity built from h, k_B, G, ħ survives only if its kg, m and s exponents are all 0.

## 3. Strip procedure
1. **Seal** the rules before reading any file (SHA-256 + ET time).
2. **Postulate.** For every t, s, ms, Hz, f, ν, τ, H/H₀, c, G, h, ħ, k_B, velocity or "rate per time": name the postulate it leans on (reference clock, conversion, continuous parameter).
3. **Strip.** Replace the clock by a reference count, and c by N_m/N_Cs.
4. **Rebuild** each final expression as a pure count or a ratio of counts. Allowed: dimensionless ratios in which every reference count cancels; lengths only as length-reference counts, and preferably as length ratios (degree 0).
5. **Missing count.** If no rebuild exists without time, c or velocity: write "MISSING COUNT: <name>". Never insert a conversion.
6. **Label** each result derived / supplied / asserted, and each occurrence: **compliant**, **fixed** (restated in counts), **excluded** (cannot be stated without c/time; dropped from final expressions, missing count named), **unit definition** (not a final expression), or **not-time** (a per-ρ or per-step rate).
7. **Editing.** Existing bytes unchanged; append a dated section; verify the prefix SHA-256 before and after push. New commits only.

## 4. Compliance checklist (every final expression)
- [ ] No time factor: no t, s, ms, Hz, τ, duration, per-time rate.
- [ ] No c, explicit or as GM/c², ħc, hν/c, km/s.
- [ ] No velocity dimension (L·T⁻¹), including inside H₀, G, ħc, √(ħc/G).
- [ ] kg, m, s exponents of any SI-constant combination are all 0, or the expression is a length-reference count.
- [ ] Supplied time-bearing measurements (f, τ, H₀, P) appear only as the source of a measured count, and their reference count cancels.
- [ ] Every missing count is named; no conversion inserted.
- [ ] Label on every claim.

## 5. Applicable files
### 5.1 Approved and rebuilt in round 2 (appended section "## No-time strip, round 2 (t94u, 2026-12-09)")
| File | Round-2 result |
|---|---|
| theory/cmb_bubble_overlap_2026-12-09.md | θ_Cs compliant (kg, m, s exponents 0); c restated as unit definition; θ_cm and x_peak·θ_cm excluded; Planck intensity normalization excluded (missing count named) |
| theory/horizon_compression_ratio_2026-12-09.md | Z restated as crossings per e-fold; f, τ only as supplied source; Kerr cancellation restated without GM/c³ |
| code/EGT_cosmology_check_FINDINGS.md (cosmology) | H₀/c → L_H = d/z; r_g = GM/c² → r_g/a = (2πN_a/N_P)²; Ω_m compliant; r* compliant |
| code/EGT_cosmology_check_FINDINGS.md (c-two) | N_src = √(λ̄_C / r_g,e), no c; value still routes through G_meas (missing count named); N_form compliant as a pure length-ratio product |

### 5.2 Flagged files — status OPEN (not stripped, not assessed, not edited)
Copied from `protocol/no_time_rule_2026-12-09.md` §5 (regex scan at d00d3ac; classes and limits as stated there). Every entry is **open** under this round-2 rule. Files under code/cr_mesh/ are listed by line number only; their contents are not reproduced. Editing these files is not approved.

- `README.md` — Hz: 53; c: 53; H0: 43; freq: 56
- `_ai_artifacts_archive/GEMINI_SYNC_KERNEL.md` — s: 14
- `_ai_artifacts_archive/MEMORY_BANK.md` — s: 13
- `_ai_artifacts_archive/PY_EGT_package_structure.md` — Hz: 760–761; s: 94; freq: 305,319,323,760,775,796,807
- `_ai_artifacts_archive/REVOLUTION/EGT_GENESIS_ANCHOR_20251231.md` — Hz: 17; freq: 10
- `_ai_artifacts_archive/SOVEREIGNTY_MANIFESTO.md` — freq: 8
- `_ai_artifacts_archive/ai_monitor` — time: 5,31; freq: 12
- `_ai_artifacts_archive/muon_proof` — s: 57
- `_ai_artifacts_archive/omni_scale_collapse.py` — H0: 45–46
- `balance/three_rocks/EXPERIMENTS_2026-09-17.md` — Hz: 10,17,61,63,75,78,80,108,112,117,168,172; s: 10,17,22–23,25,27,61,63,73–75,77,79–80,86,93–94,97–99,104,106,116,119,145–146,149,155,159,167; time: 28,77,110; freq: 78
- `balance/three_rocks/SHEET_2026-09-17.md` — Hz: 9,14,22,35,37,42,55,59,62,65,67,69–70,76–79,83,93; s: 83; freq: 20,55
- `balance/three_rocks/egt_account.json` — Hz: 12,94; freq: 93
- `balance/three_rocks/egt_account.py` — Hz: 44,58; freq: 57
- `balance/three_rocks/em_account.json` — Hz: 18,22,29,33,40,44,302,318,334; freq: 296
- `balance/three_rocks/em_account.py` — Hz: 73,75,105,108,115; freq: 103
- `balance/three_rocks/measured.json` — Hz: 25,85,125,166
- `balance/three_rocks/sheet.py` — Hz: 23,26,28,31,112,114–116,118,121–122,138,141,143–144,146,149–150,160,164,166,169–172,179; time: 11,108–109,189; freq: 44,124,145
- `code/atomic_clock_Cr.py` — s: 17,23,26,31,34,46,49,62,73–74,76,78; c: 20; H0: 14,23,31,61–62,72–73,76,81,83,100,102,113; time: 43,59–60
- `code/atomic_clock_differential.py` — s: 10,15–16,31; c: 13; H0: 10,15–16,54,58,62,83; time: 10,54; freq: 30
- `code/atomic_clock_drift.py` — s: 27–28,30,76,95; c: 19,57–60; H0: 27; time: 28,30,35,43,51,74,117; freq: 108
- `code/clean_lindblad_test.py` — c: 10; time: 7,24,47,49
- `code/connectivity_amplification_v2.py` — time: 345,382–383,390–391
- `code/cosmic_em_gravity.py` — s: 28,133,192,209,399,457–458,468–469,483–484,491,860–861,1057; c: 27,278,281–283,855–856,1090,1163; H0: 131,133,138,141,235–236,366,395–396,399–402,404–408,410,416,440,515–516,519,568,579,594–595,611,825–826,856–857,860–861,866–867,869,871,951,983,1090,1125,1128–1131,1133–1134,1136,1139,1143,1145,1212,1214–1215; time: 103,393,400,650,658,700–701,788,858–859,869,910,912,945,949,1112,1215
- `code/cr_mesh/API_USAGE.md` — s: 69,127; time: 31,80–81,116
- `code/cr_mesh/BASELINE_2026-08-29.md` — Hz: 21,46,55,75; s: 14; time: 87; freq: 21
- `code/cr_mesh/CURRENT_COIL_FIRMWARE.md` — s: 18
- `code/cr_mesh/README_v1_api.md` — s: 24,58; time: 47
- `code/cr_mesh/cr_adversary.py` — time: 38,42
- `code/cr_mesh/cr_api_auth.py` — time: 4,18,54,73,80,88,91,103,121
- `code/cr_mesh/cr_api_full_acceptance.py` — s: 34,61,66,80,87,94; time: 5,11,63
- `code/cr_mesh/cr_api_supervisor.py` — s: 23,69,80,119; time: 25,69,113,127,132–133,137
- `code/cr_mesh/cr_billion_reform.py` — s: 87; time: 16,28,33,52,56,77,90,101,105
- `code/cr_mesh/cr_bridge_brian.py` — time: 18,35,53,58–60,74,79,125,129; freq: 88
- `code/cr_mesh/cr_bridge_cadence.py` — s: 141; time: 21,61,122,127,138,141,147,151; freq: 83
- `code/cr_mesh/cr_bridge_teensy.py` — s: 17,90; time: 21,50,72–73,96,100
- `code/cr_mesh/cr_coil_api.py` — Hz: 181,202,487; s: 7,113,116,180–181,202,487,563–564,570; time: 15,20,37,39,63,77–78,88,112–113,124,126–127,133,194,207,213,216,305,312,314,372,378–381,398,407,470–471,479,535–536,544,560,564,593; freq: 408
- `code/cr_mesh/cr_coil_link_pi5_com10.py` — s: 11,22,70,74,90,126,129; time: 13,36,46–47,51,75,80–81,92–93,134–135
- `code/cr_mesh/cr_coupled_tunnel.py` — s: 54,83–84,182,273,278,288,641,652; time: 59,108,183,188,353,378
- `code/cr_mesh/cr_five_phase.py` — time: 11,29,40–41,49,53,62,80,87,114; freq: 17,48,51,58,71,78,89,112
- `code/cr_mesh/cr_governor.py` — s: 55,105; time: 23,43–44,79,82,91–92,114–115
- `code/cr_mesh/cr_hum_vs_coil.py` — s: 60,62; time: 20,44,61–62,65,115
- `code/cr_mesh/cr_ladder_shepherd.py` — time: 17,66,72
- `code/cr_mesh/cr_lattice_api.py` — s: 69,86,119,187,230,256,304–306,310,312,316,361,391,398,580,586,597–598,628,660,667,720,839,904,910; time: 16,26,28,91,145,164,228,358,386,402,407,410,414–415,418–419,580,660,709,818,830,837,909
- `code/cr_mesh/cr_llm_flow.py` — time: 28,67,70
- `code/cr_mesh/cr_llm_flow_experiment.py` — time: 22,47,51,53,110,117,130,134
- `code/cr_mesh/cr_make_signature.py` — s: 45; time: 19,25,43–44,47; freq: 71
- `code/cr_mesh/cr_memory_audit.py` — s: 8; time: 29,126,139
- `code/cr_mesh/cr_monitor.py` — s: 95,167
- `code/cr_mesh/cr_next_vote16.py` — time: 31,91
- `code/cr_mesh/cr_next_vote17.py` — time: 32,92
- `code/cr_mesh/cr_next_vote25.py` — s: 18,36,73,79; time: 24,64,66–67,77,114
- `code/cr_mesh/cr_node_register.py` — s: 7,10; time: 16,19,88–89,96
- `code/cr_mesh/cr_phone_node.py` — s: 152; time: 16,135,148,152,156,162,177,183
- `code/cr_mesh/cr_resolver.py` — s: 12,30; time: 19,24,48,62,87
- `code/cr_mesh/cr_rmap.py` — time: 17,54,75
- `code/cr_mesh/cr_router.py` — time: 17,25,70,101,495
- `code/cr_mesh/cr_router_redis.py` — s: 82; time: 19,70,72
- `code/cr_mesh/cr_scale_limit.py` — s: 40; time: 10,15,31,37
- `code/cr_mesh/cr_supervisor.py` — Hz: 74,76,80–81,84; s: 104,197; time: 25,91,131,173,177,183,190,192,198–199
- `code/cr_mesh/cr_sweep_bridge.py` — Hz: 47,58,95,113,120,161,192,247,250,254; s: 47,205; time: 20,35,50–51,64,111,125,179,187,196,198–199,204,207,210,213,228,233–234,241,275,279; freq: 15,18,66,103,112–113,123,158–159,166,180,191–192,205–206,214–215,217,228,238,247,250,253–257
- `code/cr_mesh/cr_tree.py` — s: 139,154,159,335; time: 21,28,151–152,158,211,446,451,457,461,463
- `code/cr_mesh/cr_tunnel.py` — s: 14,157; time: 19,144,148,151
- `code/cr_mesh/cr_tunnel_api.py` — time: 12
- `code/cr_mesh/cr_tunnel_stress.py` — s: 8,28,34,79,81,92,104; c: 28; time: 8,18,32,54–56,61,65–66,72,75; freq: 29
- `code/cr_mesh/cr_tworocks_throughput.py` — Hz: 21,83,87,121,124; s: 6,11,18,83; time: 6,35,103,114
- `code/cr_mesh/cr_v1_acceptance.py` — s: 73–75,92
- `code/cr_mesh/cr_v1_api.py` — s: 177,181–182; time: 5,21,182
- `code/cr_mesh/cr_worker_redis.py` — s: 99; time: 23,77,96,99,106
- `code/cr_mesh/data/llm_push_complete_20261003.txt` — s: 30,37; time: 39
- `code/cr_mesh/llm_push.py` — s: 85–86; time: 7,9,61,63,65,69,91,94,97
- `code/cr_mesh/logs/coil_link_run_20260928.log` — time: 36
- `code/cr_mesh/sweeps/hold_window_20260829_servo_v3.jsonl` — freq: 1–21
- `code/cr_mesh/sweeps/long_window_20260830_60min.jsonl` — freq: 1–61
- `code/cr_mesh/sweeps/matched_control_20260830.jsonl` — freq: 1–61
- `code/cr_mesh/sweeps/rerun_window_20260830.jsonl` — freq: 1–61
- `code/cr_mesh/sweeps/scatter_control_20260830.jsonl` — freq: 1–21
- `code/cr_mesh/teensy_five/teensy_five.ino` — s: 25; time: 5,25,32; freq: 23–24
- `code/cr_mesh/teensy_multi/teensy_multi.ino` — Hz: 15; s: 20; time: 32; freq: 21
- `code/cr_mesh/teensy_rm3100/RM3100_WIRING.md` — Hz: 115; s: 110; time: 111; freq: 3
- `code/cr_mesh/teensy_rm3100/teensy_rm3100.ino` — Hz: 6,14,20,28; s: 36,175,181; time: 20,31; freq: 3
- `code/cr_mesh/teensy_sweep/teensy_sweep.ino` — Hz: 18,57,259; s: 49,250,256,259,445,458–462; time: 57,106,125,250; freq: 31,37,39,41,43,83,90,104,106,213,253,343,373,490,581,583
- `code/cr_mesh/teensy_three_rocks/BOARD_PINOUT_FULL_2026-09-15.md` — Hz: 37
- `code/cr_mesh/teensy_three_rocks/WIRING.md` — Hz: 49–50; time: 33; freq: 49
- `code/cr_mesh/teensy_three_rocks/WIRING_v2_2026-09-15.md` — freq: 45
- `code/cr_mesh/teensy_three_rocks/ask_rungs.py` — s: 21,32; time: 16,22,25,34–35,44,54–55,58–59,61–62; freq: 14,21,25
- `code/cr_mesh/teensy_three_rocks/calib_clock.py` — Hz: 5,11,15,58; s: 11–13,16–17; time: 13,21,27–28,37,39–40,45,52,55,60,64,68–69; freq: 48
- `code/cr_mesh/teensy_three_rocks/calib_clock_decode.py` — Hz: 68,75,78; freq: 1,51,75
- `code/cr_mesh/teensy_three_rocks/data/README.md` — Hz: 4; freq: 4–5,13
- `code/cr_mesh/teensy_three_rocks/data/ask_rungs_schedule_20260917_180150.json` — freq: 5
- `code/cr_mesh/teensy_three_rocks/data/ask_rungs_schedule_20260917_183019.json` — freq: 5
- `code/cr_mesh/teensy_three_rocks/data/ask_rungs_seal_2026-09-17.json` — Hz: 2; s: 5; time: 4
- `code/cr_mesh/teensy_three_rocks/data/chsh_baseline_2026-09-14.md` — Hz: 3
- `code/cr_mesh/teensy_three_rocks/data/fft_bench_20260918_052706.csv` — Hz: 1; freq: 1
- `code/cr_mesh/teensy_three_rocks/data/fft_bench_HOLD_20260918_052653.csv` — Hz: 1; freq: 1
- `code/cr_mesh/teensy_three_rocks/data/per_pin_diagnostic_2026-09-15.log` — Hz: 2–7
- `code/cr_mesh/teensy_three_rocks/data/per_pin_diagnostic_2026-09-15.md` — freq: 3
- `code/cr_mesh/teensy_three_rocks/data/read_bench_20260918_052644.csv` — freq: 1
- `code/cr_mesh/teensy_three_rocks/data/read_bench_summary_20260918_052644.csv` — freq: 1
- `code/cr_mesh/teensy_three_rocks/data/sep_CTRL2.json` — freq: 6
- `code/cr_mesh/teensy_three_rocks/data/sep_CTRL2_noshunt_0611.json` — freq: 6
- `code/cr_mesh/teensy_three_rocks/data/sep_CTRL2_shunt_0625.json` — freq: 6
- `code/cr_mesh/teensy_three_rocks/data/sep_CTRL_coil2_pulled.json` — freq: 5
- `code/cr_mesh/teensy_three_rocks/data/sep_S0.json` — freq: 5
- `code/cr_mesh/teensy_three_rocks/data/sep_S1.json` — freq: 5
- `code/cr_mesh/teensy_three_rocks/data/separation_geometry.md` — Hz: 24; freq: 83
- `code/cr_mesh/teensy_three_rocks/data/superpos_switch_2026-09-15.json` — freq: 2
- `code/cr_mesh/teensy_three_rocks/data/superpos_switch_2026-09-15_RAWS.json` — freq: 3
- `code/cr_mesh/teensy_three_rocks/fft_bench.py` — Hz: 5,170; s: 3; tau: 80,82,105–107; time: 12; freq: 5,10,69,75–77,93,99,101,116,118–119,141,149,158,170,173–174,183,186,188
- `code/cr_mesh/teensy_three_rocks/measure_rods.py` — s: 21,26; time: 5,15,18,25–26,34,38; freq: 3,21,24,55,66
- `code/cr_mesh/teensy_three_rocks/ping_followers.py` — Hz: 3,65,93; s: 5,7,69–70,72,93,98,104; time: 17,33,40–41,44,64,71–72,78,107,111,115; freq: 15,26
- `code/cr_mesh/teensy_three_rocks/read_bench.py` — time: 14–15,100; freq: 91,102,114,122–123,132
- `code/cr_mesh/teensy_three_rocks/separation.py` — Hz: 4,48,60,69,91; s: 25,30; time: 6,19,22,29–30,38,42; freq: 25,28,42,49,59,75,80,84,100
- `code/cr_mesh/teensy_three_rocks/state_console.py` — s: 10,15,37; time: 20,28,44–45,55,57,60,68,71–72,76,87,104–105,109,114,119,134,142,148–149,152,156
- `code/cr_mesh/teensy_three_rocks/teensy_three_rocks.ino` — Hz: 15,69; s: 19; time: 3,19; freq: 21,24
- `code/cr_mesh/teensy_three_rocks/teensy_three_rocks_punch.ino` — Hz: 15,73; s: 19; time: 3,19; freq: 21,24
- `code/cr_mesh/teensy_three_rocks/tstate_publish.py` — s: 23; time: 25,42,50,64; freq: 15,17,37–38,48,53,68,82–83
- `code/cr_mesh/teensy_three_rocks_orig/teensy_three_rocks_orig.ino` — Hz: 15,83; s: 19; time: 3,19; freq: 21,24,45,239
- `code/cs_rb_verify.py` — Hz: 15–18,49; s: 61,102
- `code/cs_rb_weight_split.py` — s: 37; c: 27,64,66–69; freq: 62
- `code/derive_geometry_spines.py` — time: 52
- `code/derive_gravity_from_Cr.py` — s: 494–495,498,500,504,689–692; tau: 683–684; c: 521; H0: 289,469,485,489,491,495,500,502,504,507,656,679–681,683–685,699; time: 469,647,649,683,690,719,724
- `code/derive_rstar_standoff.py` — freq: 12
- `code/egt-kernel-v56_1.cpp` — s: 7
- `code/galactic_em_gravity.py` — s: 30,41–42,436,440–442,452–453,459,464; c: 29; time: 294,360,733,741,749,794–795,821
- `code/mass_decomposition.py` — time: 61,71
- `code/mesh_clock_substrate.py` — s: 19,41; tau: 20; time: 67; freq: 7,30,38
- `code/millennium_problems_Cr.py` — s: 388; c: 37; H0: 9,41,752; time: 475,717; freq: 184,495,498,500
- `code/omega_and_G_check.py` — s: 10,15; c: 13,55; H0: 10,35,55,69
- `code/pico_ad7606/WIRING.md` — Hz: 39,56,58; s: 36,56; time: 26
- `code/pico_ad7606/build/.ninja_log` — time: 38,56
- `code/pico_ad7606/build/CMakeFiles/CMakeConfigureLog.yaml` — s: 5257,5474
- `code/pico_ad7606/build/build.ninja` — time: 244,247,280,283,1116
- `code/pico_ad7606/build/pico_ad7606.dis` — c: 2343,4383,6532,6573,6588,7815–7817,8492,10432,10436,12362,14340,16327,18262,20109,22027,24000,24002,24266,25983,26016,26582,26769,27072,27540,28324
- `code/pico_ad7606/build/pico_ad7606.elf.map` — s: 2639; c: 4192–4193,4629,5339; time: 36,38,416–418,420,422,424,426,428,430,432,434,436,438,440,442,444,446,448,529–531,533,535–547,549,551,553,555,557,559,561–563,565,567,569–573,575,937,939,2534,2537,2774,2776,2778,2781,2784,2787,2790,2793,2796,2799,2802,3695,3752,4039,4041,4120,4209,4217,4356,4410,4475,4559,4666,4754,4819,4925,5131,5345; freq: 722
- `code/pico_ad7606/main.c` — Hz: 14–15,39; time: 15,151–154,156–158
- `code/pioneer_probe_anomalies.py` — s: 80,82–84,102,106,154,156; c: 24; H0: 19,101–103,105,116,119,125,141; time: 19,154
- `code/poincare_Cr_no_surgery.py` — tau: 212,404–405,446; time: 21,65,117,122,127,147,152,168,170–171,182,212–213,289,307,334,356,423,443–444,446
- `code/quantum_from_Cr.py` — s: 190; c: 50; time: 203,207,210,234,585; freq: 331
- `code/redshift_Cr_collision.py` — s: 42; c: 29,33,42; time: 6,9,26
- `code/sha256_Cr_miner.py` — s: 242,359; H0: 40,103; time: 30,233,241,344,358,575,582,592
- `code/sha256_avalanche_trace.py` — H0: 27,47
- `code/sha256_gradient_killtest.py` — H0: 67
- `code/solar_em_gravity.py` — s: 34,57,131,135–136,177,379–381,392–393,407–408,419; c: 33,438–439; time: 412,544
- `code/survivor_knife_test.py` — s: 16; H0: 16,28,30,70,72,88,92
- `code/teensy_ad7606/POWER_STATEMENT.md` — s: 4,9–10,26; time: 10
- `code/teensy_ad7606/WIRING.md` — Hz: 69; s: 84,91,107; time: 85
- `code/teensy_ad7606/ad7606_capture.py` — s: 18–19,49–50,58,103; time: 18–19,22,57,67,71,76,83,85–86,91–92,99,103,106,108,110,112,120,131–132
- `code/teensy_ad7606/ad7606_realized_phase.py` — Hz: 111; s: 10; freq: 11,59,88
- `code/teensy_ad7606/teensy_ad7606.ino` — time: 27,247; freq: 33,39,262,276
- `code/teensy_ads1256/WIRING.md` — Hz: 53; s: 63; time: 61; freq: 45–46
- `code/teensy_ads1256/ads1256_capture.py` — s: 16,32,66; time: 18,34,39,41,44,59–60,64,66,76,86; freq: 10,34
- `code/teensy_ads1256/ads1256_phase_verify.py` — Hz: 63; s: 11,63,93
- `code/teensy_ads1256/coil_speed_fw_lockin_v1.py` — Hz: 17–18,126,183,206–207,247,260,263,267,276–277,281,295–296; s: 15,165–166,209,230,246,268,282,303,308; tau: 18,209; time: 23,25,52,70–71,76,91,94–95,100,103–104,114,118,162,165,234,248,256,265,274,279; freq: 58,61,124–126,163,182,228,245
- `code/teensy_ads1256/coil_speed_fw_phase_v1.py` — Hz: 9–10,52,143,261,294–295,307–308,327–328,330; s: 167,169–170,187–190,290,342–343,350; tau: 10,341; time: 15,17,19,46,58–59,64,72,74–75,86,88,187,189,241,248,252,259–260,269,275,292,295,299,301,305,308,312,314,318,360; freq: 118,130–131,141–143,152,177–178,210,242,244,259,376,378
- `code/teensy_ads1256/coil_speed_impulse_v1.py` — Hz: 9,440; s: 8–9,11–12,15,18,24–26,28,63,147,186,301–303,336–343,357–359,361,372–373,375–381,385–386,390–391,398,406,442,445,483,504; time: 11,17,34,36,68,77–78,83,91,94–95,97,107,145,153,178,188–189,191,203,207,278–280,285,296,431,455,462,468; freq: 478,480,487
- `code/teensy_ads1256/data/egt_control_20261115_082214.json` — Hz: 45
- `code/teensy_ads1256/data/egt_driveon_20261115_075350.json` — freq: 7
- `code/teensy_ads1256/data/egt_listen_20261115_074656.json` — freq: 9
- `code/teensy_ads1256/data/egt_twotone_20261115_073052.json` — freq: 9
- `code/teensy_ads1256/data/freq_sweep_fine_v1_20261126_165138/freq_sweep_fine_v1.json` — Hz: 26; freq: 3,10
- `code/teensy_ads1256/data/freq_sweep_fine_v1_20261126_172030/freq_sweep_fine_v1.json` — Hz: 26; freq: 3,10
- `code/teensy_ads1256/data/freq_sweep_twotone_v1_20261126_174740/freq_sweep_twotone_v1.json` — freq: 3
- `code/teensy_ads1256/data/freq_sweep_v1_20261126_160843/freq_sweep_v1.json` — freq: 3,10
- `code/teensy_ads1256/data/signal_hunt_v1_20261127_125708/signal_hunt_v1.json` — freq: 279,415,551,687,823,959,1095,1231,1367,1503,1639,1775,1911,2047,2183,2319,2455,2591,2727,2863
- `code/teensy_ads1256/data/xor_shield_test_v1_c1_20261127_120138/sealed_prediction.json` — time: 12; freq: 8
- `code/teensy_ads1256/data/xor_shield_test_v1_c1_20261127_120138/xor_shield_test_v1.json` — time: 42; freq: 38
- `code/teensy_ads1256/data/xor_validation_v1_20261127_103923/sealed_prediction.json` — Hz: 13,20; time: 20
- `code/teensy_ads1256/data/xor_validation_v1_20261127_103923/xor_validation_v1.json` — Hz: 30,37; time: 37
- `code/teensy_ads1256/data/xor_validation_v2_20261127_110215/sealed_prediction.json` — Hz: 7,16–17,21,27–28,30; s: 6,23; freq: 6,17,28,30
- `code/teensy_ads1256/data/xor_validation_v2_20261127_110215/xor_validation_v2.json` — Hz: 39,48–49,53,59–60,62,254; s: 31,38,55; freq: 31,38,49,60,62
- `code/teensy_ads1256/egt_60hz_sanity.py` — Hz: 4,7,12,29,79,92,94,112,114,130,132,151,154,174,205,216,218–219,221,232–233,237,247,263,266,280,283,287,290,292,296,312,326,332; freq: 48,51,55,61,207,257,261
- `code/teensy_ads1256/egt_counts_to_ft.py` — Hz: 143,147,150,185,191,194–195,215,271,279,291,336,342,351,355–357; s: 291,296; time: 287; freq: 86,89,92,130,146,156,158,217,225,245,267,291,313,315,329
- `code/teensy_ads1256/freq_sweep_fine_v1.py` — Hz: 2,5,113,131,133,166,201,243,275; s: 103,105–106,148; time: 12,14,16,44,53–54,59,66,68–69,78,80,116,122,126,134–135,143,150,170,173,193,271; freq: 2,4,7–8,12,48,51–52,85,92–93,113,117,123,134,165–166,168–169,177,179,206–207,214,232,236,245–246,261,266,273,282
- `code/teensy_ads1256/freq_sweep_twotone_v1.py` — Hz: 5,9,31,34,120,138,141–142,175,178,208; s: 110,112–113,157; time: 15,17,19,51,60–61,66,73,75–76,85,87,123,129,133,143–144,152,159,186,189,211,283; freq: 2,5,8,15,92,99–100,120,130,141,143,175,201,278,294
- `code/teensy_ads1256/freq_sweep_v1.py` — Hz: 2,5,28,114,134,167,194,233–234; s: 104,106–107,149; time: 12,14,16,44,54–55,60,67,69–70,79,81,117,123,127,135–136,144,151,171,174,186,244; freq: 2,5,7–8,12,48–49,52–53,86,93–94,114,118,124,132,135,166–167,169–170,179,181,199–200,206,217,220,239,246,254
- `code/teensy_ads1256/grid_2d_v1.py` — Hz: 6,149,174,195,207,229,279; s: 9–10,154,168,201,266,279; time: 14,16,38,44,57–58,63,69,72,74,80,85–86,91,136,163,170,185,198,203; freq: 96,103–104,120,122–124
- `code/teensy_ads1256/grid_3d_v1.py` — Hz: 6,147,173,196,208,301,315,328; s: 9–10,153,167,202,288,301,325,328; time: 14,16,37,43,56–57,62,68,71,73,79,84–85,90,135,162,169,185,199,204; freq: 95,102–103,119,121–123
- `code/teensy_ads1256/inverse_push_c1_v1.py` — Hz: 8,148,172,191,203,212–214,252; s: 11–12,152,166,197,239,244–245,252; time: 16,18,39,45,58–59,64,70,73,75,81,86–87,92,137,161,168,180,194,199; freq: 97,104–105,121,123–125
- `code/teensy_ads1256/inverse_push_v2.py` — Hz: 5,145,168,187,199,208–210,247; s: 8–9,148,162,193,234,239–240,247; time: 13,15,36,42,55–56,61,67,70,72,78,83–84,89,134,157,164,176,190,195; freq: 94,101–102,118,120–122
- `code/teensy_ads1256/kernel_timing_push.py` — Hz: 246,391; s: 10,129–130,140,197,199,273,285; time: 31,95,133–135,140–141,147,149,155,159,162,164,229,255,262,270,340,351
- `code/teensy_ads1256/mesh_state_lockin_v1.py` — Hz: 8–10,15,154,184,191–192,236,257; s: 13–14,97,124,126–127; time: 23,25,54,63–64,69,77,79–80,89,91,97,136,164,175,179,189,193,201,213,216,244,290; freq: 4,96,110–111,133,191–192
- `code/teensy_ads1256/phase_force_fine_v1.py` — Hz: 10,142,177; s: 114,116–117,162; time: 13,15,17,50,64–65,70,77,79–80,89,91,127,132,137,148–149,157,164,183,185,195,213,215,244,257,302; freq: 96,103–104
- `code/teensy_ads1256/phase_force_roundrobin_v1.py` — Hz: 12–13,32,147,183; s: 118,120–121,168; time: 16,18,20,51,68–69,74,81,83–84,93,95,131,137,142,154–155,163,170,192,195,207,223,226,251,321; freq: 12,100,107–108
- `code/teensy_ads1256/signal_hunt_v1.py` — Hz: 9,18,169,174,194,229,233,236,287,305–306,313,336; s: 9,12,194–197,229; time: 25,27,44,50,89–90,95,101,104,106,112,117–118,123,186,206,220,235,242,262,269,276,283,295,308; freq: 10,23,53,66,128,135–136,154,156–158,231–234,236,238–240,244,246,248–249,332–333
- `code/teensy_ads1256/sweet_spot_shield_v1.py` — Hz: 14,170,173,208,233,239,264; s: 11,228,233; time: 17,19,48,54,67–68,73,95,98,100,106,111–112,117,150,159,183,194,212; freq: 41,66,76,83–84,133,135–137,237–239
- `code/teensy_ads1256/teensy_ads1256.ino` — Hz: 62,90; s: 94; time: 43; freq: 37,43,47–48,54,76–80,83,177,183,245,305,308,388
- `code/teensy_ads1256/xor_amp_offset_sweep_v1.py` — Hz: 272; s: 291; time: 15,17,45,66–67,72,94,98,102,105,111,116,118,124,138,140,259,263,287,293,296,299–300,309,311; freq: 75,82–83
- `code/teensy_ads1256/xor_amp_sweep_v1.py` — Hz: 35,312; s: 13,38,332; time: 18,20,55,68–69,74,104,108,112,115,121,126,128,134,149,151,299,303,327,334,337,340–341,350,352; freq: 77,84–85
- `code/teensy_ads1256/xor_free_run_v1.py` — Hz: 30,100,102; s: 7,117,178; time: 9,12,14,16,46,58–59,64,87,91,95,103,112,119,122,125–126,135,137,149,151,157,160,164,170,176,179,182,187,191,344; freq: 67,74–75,183,193
- `code/teensy_ads1256/xor_mirror_test_v1.py` — Hz: 35,328; s: 41–42,196,349; time: 8,12,16,18,20,40,60,72–73,78,83,85,118–121,136,143,156,159,224,226,296,315,319,344,351,354,357–358,367,369,383,388,391,404,422,430,434,460,473,475; freq: 12–13,88,95–96,104,107
- `code/teensy_ads1256/xor_mirror_test_v2.py` — Hz: 34,331; s: 353; time: 9,12,15,17,19,57,69–70,75,80,82,115–117,132,138,149,151,218,220,294,317,322,348,355,358,361–362,371,373,387,391,394,407,426,434,438,485,487; freq: 12,85,92–93,101,104
- `code/teensy_ads1256/xor_offset_combined_v1.py` — Hz: 10,32,158–159; s: 130,132–133,180; time: 14,16,18,68,80–81,86,93,95–96,105,107,143,148,153,166–167,175,182,211,213,242,295,322; freq: 112,119–120
- `code/teensy_ads1256/xor_offset_fine_grid_v1.py` — Hz: 11,32,129–130; s: 149; time: 14,16,18,48,60–61,66,73,75–76,85,87,113,118,124,135–136,144,151,169,171,189,203,205,226,283,320; freq: 92,99–100
- `code/teensy_ads1256/xor_ping_test_v1.py` — Hz: 39,122; s: 7–9,11–12,141,424; time: 6,17,21,23,25,58,70–71,76,81,83,106–107,112,136,143,146,149–150,159,161,175,183,186,192,196,201–202,208,214,218,223–224,230,236,239,243,247,408,416; freq: 86,93–94
- `code/teensy_ads1256/xor_shield_test_v1.py` — Hz: 14,204,318,323,330; s: 13; time: 27,29,61,67,81–82,87,109,112,114,120,125–126,131,141–142,177,186,213,225,251,266,292; freq: 14,90,97–98,152,154–156,204,218,316–318
- `code/teensy_ads1256/xor_td_sweep_v1.py` — Hz: 33,290; s: 12,309; time: 17,19,46,67–68,73,95,99,103,106,112,117,119,125,139,141,277,281,305,311,314,317–318,327,329; freq: 76,83–84
- `code/teensy_ads1256/xor_validation_v1.py` — Hz: 14,232,261,263,278,496; s: 13; time: 22,24,55,67,95–96,101,123,127,129,135,140,143,155,157,206,215,242,277,280,299,315,343; freq: 104,111–112
- `code/teensy_ads1256/xor_validation_v2.py` — Hz: 7,9,18,249–250,267,279,281,283,288,298,300–301,306,308,310,366–367,379,399,401,424,464,507,511; s: 5–6,9,17,264,291–293,530; time: 25,27,60,72,100–101,106,128,132,135,141,146,148,154,166,168,223,232,261,327,343,373; freq: 7–8,109,116–117,181,183–185,249,264,282,300,302,307,309,454–458,461,463–464,530
- `code/teensy_ads1256/xor_vocab_mapper_v1.py` — Hz: 41,365; s: 49,172,382; time: 9,15,22,24,26,43,62,74–75,80,119,152,204,231,235,354,358,366,377,384,387,390–391,400,402,416,420,423,432–433,439,445,457,459,481,491,517,534–536,644,657–658; freq: 83,90–91,99,102,305,341
- `code/two_rocks_breaking_point.py` — s: 29,346,356,369; time: 28,30–31,268,373,426,433
- `code/two_rocks_integration.py` — s: 247,329,525,528; time: 131,203
- `code/two_rocks_quantum_wall.py` — s: 41,77,105; time: 15,21,46,50,65,92,100,105
- `code/two_rocks_scaleup.py` — time: 28,96,98
- `code/two_rocks_silicon.py` — Hz: 204–205,390; s: 44,207; time: 89,125,197,204,248,255,390–391; freq: 350
- `code/two_rocks_three_postulates.py` — time: 557
- `code/universal_drift_derivation.py` — s: 12,15,33,51,57–58,75–76; c: 11; H0: 6–7,12,18,21–28,33,37–39,41–42,44,48–51,57,61,75–76; time: 21,23,25,27–28,30,32,35,37,41,67; freq: 43
- `code/universe_circuit.py` — s: 125,314–315; c: 10,17; H0: 18,125,216,263,265–266,274,312; time: 274; freq: 237
- `code/universe_circuit_clean.py` — s: 27,38,189,305,312–313,385,596,603–604; c: 26,41,578; H0: 15,37–38,104,193,298–299,302,305,320,338,385–386,453,596,635; time: 181,320; freq: 320,385,513,548
- `code/vliw_physics_input.py` — s: 43; H0: 119
- `code/weight_redshift_split.py` — c: 16,47–49,62–63; freq: 46,76
- `drafts-unpublished/millennium-problems-Cr-2026-08-08.md` — Hz: 486; s: 200,459; tau: 381; H0: 34,504; time: 248,371
- `drafts-unpublished/universe-circuit-2026-08-08.md` — H0: 16,34,141,190,200,210,213,252,254,256,258,268,270,272,356; time: 10,57,130,213; freq: 186,382
- `empirical/3 Rocks` — s: 22,91; freq: 100
- `empirical/README.md` — H0: 7–8; freq: 9
- `empirical/y formation` — s: 24; freq: 8
- `hardware/README.md` — Hz: 11
- `lightning-equalization/EGT_COMPLETIONS_ADDENDUM.md` — tau: 40; time: 30,36
- `lightning-equalization/hypothesis/HYPOTHESIS_PAPER.md` — time: 28
- `lightning-equalization/indistinguishability/INDISTINGUISHABILITY.md` — s: 32
- `lightning-equalization/jupiter/JUPITER_PAPER.md` — Hz: 25,80; s: 9,24,27,37,46; time: 9,21,26,37–38,60; freq: 25,46
- `lightning-equalization/kilogram-loop.md` — Hz: 28; s: 42; c: 15,39,72; H0: 11; time: 25; freq: 11,27–29,39,45
- `lightning-equalization/probability-weights/PROBABILITY_WEIGHTS.md` — s: 20
- `lightning-equalization/saturn/SATURN_PAPER.md` — s: 28; H0: 24
- `predictions/README.md` — Hz: 13,33; c: 13,33; freq: 16,35
- `predictions/egt-squeezing-prediction.md` — Hz: 26,28,30–33; time: 58; freq: 22,59
- `predictions/matterwave-ropt-turnover.md` — time: 70
- `predictions/triadic-ghz-mermin-test.md` — time: 33
- `predictions/verification-matrix.md` — Hz: 20; H0: 8,55; time: 36,72; freq: 60
- `theory/egt-core-reduction.md` — c: 105; time: 101,123
- `theory/egt-main.tex` — Hz: 96; c: 96; H0: 17; freq: 96,98
- `theory/maxwell_strip_gauss_2026-12-09.md` — s: 58,74,82,118; time: 23,26,53,58,124,143
- `theory/maxwell_strip_induction_2026-12-09.md` — s: 58,74,102,115–116,138; time: 23,26,53,58,81–82,86,89–90,95,100,105,107–108,115,136,138,143
- `theory/maxwell_strip_lorentz_2026-12-09.md` — s: 58,74,81,90; time: 23,26,53,58,81,90,93,111
- `theory/schwarzschild_reduction_2026-12-09.md` — s: 64,122,133; c: 21,32,35,39,66,129,134; time: 59,63
- `theory/six-constants-origin.md` — time: 37
- `theory/spherical_promotion_2026-12-08.md` — Hz: 64,66–70,73,79,106–107,110; s: 70; time: 12,20–21,30,42; freq: 64,74,108
- `theory/two_rocks_core_derivation_2026-12-08.md` — Hz: 287; s: 56,263; c: 239; time: 105,146,174,248,305–306

Total: 237 files, all **open**.

## 6. Missing-count register (round 2; supersedes round-1 §6)
| ID | Missing count | Blocks |
|---|---|---|
| M-b1 | thermal crossings per framework transfer | deriving θ_Cs = 6.176663 (2.725 K) |
| M-b2 | N_complete = 64 → crossing position or ℓ | a CMB prediction |
| M2-b3 | length-reference completions per photon crossing, from counts rather than the c definition | a wavenumber-axis CMB position (θ_cm) and the Planck intensity normalization 2hν³/c² |
| M-c1 | ring steps per reference crossing (or per detector sample) | f alone, τ alone |
| M-c2 | ring index of a ringdown | Q_eff as a prediction |
| M-c3 | the relaxing count and its capacity | the ringdown as count re-expansion |
| M-d1 | L_H/r* = 8.906534×10¹⁴ from framework counts | the G form |
| M-d2 | r*/r_g ≈ 1.0436×10⁸ from framework counts | the G form |
| M-d3 | N_src = 2.389222×10²² from the two-rock axiom | G |
| M2-d3a | electron gravitational radius as a length count, r_g,e/λ̄_C (equivalently M_sun/m_e as a count), obtained without G in SI units | a c-free, time-free measured value of N_src |
| M-d4 | model-free distance-to-redshift count pairs behind H₀ | L_H |
| M-d5 | the spin formula's 2π | Ω_m = 1/π, N_src relation |

## 7. Not used
α/137 is not used. The quadratic X² − 137X + 402 = 0 is not a derivation; it is circular, because it returns any target number as a root. λ = 0.001 is [asserted] and not used. No sealed file is edited. No value is attributed to any person.
