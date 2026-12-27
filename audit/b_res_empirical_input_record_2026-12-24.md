# B_res Empirical Input Record (t147u, 2026-12-24)

Collective EGT / Two Rocks framework record. This files the B_res part of the t146u empirical-inputs audit (2026-12-23, local folder egt_audit/empirical_inputs_audit_2026-12-23) as a sealed, labeled record. Companion records: audit/a_egt_empirical_input_record_2026-12-24.md and audit/kappa_empirical_input_record_2026-12-24.md. Existing files are untouched.

Source of the record: AUDIT_empirical_inputs.md sections 1, 3 and 6, empirical_inputs_locations.csv and exact_check.out in the t146u audit folder; t146u seal sha256 3397fea77998cf6a898e638960545a7f12349d30e0319e4c92b6a077d6f727f0. Repo state at the t146u audit and at this filing: origin/main 5c6040d.

Hygiene note: this record carries no banned symbol or decimal literal. Source values are named by their constant or written as exact fractions of the values already given in the t146u audit (the recorded B_res value is 1209776/100000 fT). The verbatim quotes are in the local t146u audit, table rows B1 to B30.

Base layer for "derivation from base postulates": the Two Rocks mechanism (two hands of non-negative integer counts, the emptying merge) plus P1 to P6 (code/two_rocks_silicon.py lines 7 to 12). Both are SUPPLIED (BASE POSTULATE).

## 1. Sources (pedigree-bearing locations)

The CSV holds 1869 B_res hit lines across 376 distinct repo/file locations (365 distinct paths); 562 of those lines are marked NOT A CLAIM and carry no pedigree. Pedigree-bearing lines, with the constant named in place of the recorded value:

| # | source | path:line | content | label |
|---|---|---|---|---|
| B1 | EGT-Revolution-OS | theory/egt-constants.json:4 | the value stored under the key "B_res"; unit not in file | EMPIRICAL INPUT (PEDIGREE) |
| B2 | EGT-Revolution-OS | README.md:33 | B_res in fT, "ultramagnetic resonance", said to match the IEN-CsF1 clock calibration, Levi et al. 2004 | value EMPIRICAL INPUT (PEDIGREE); match EJECTED |
| B3 | EGT-Revolution-OS | README.md:45 | B_res in fT matches the calibration residual in Levi et al. 2004, "an independent measurement not associated with EGT" | match EJECTED; README still carries it |
| B4 | EGT-Revolution-OS | theory/egt-main.tex:52-53 | the B_res field "is derived from the EGT factors", followed by the value only | ASSERTED: derivation claimed, none shown |
| B5 | EGT-Revolution-OS | theory/egt-main.pdf:52 (pdftotext) | eq (2): B_res in fT and in T | EMPIRICAL INPUT (PEDIGREE), units given |
| B6 | EGT-Revolution-OS | theory/egt-main.pdf:54-55 | eq (3): B_res over the kernel prefactor and B_res over the A_EGT integer form | arithmetic; second printed unit EJECTED |
| B7 | EGT-Revolution-OS | empirical/atomic-clock-proof.pdf:25-32 | the caesium CCA is the defining parameter for B_res; the fractional offset given as 368 times 10^(-16); B_res in T | claimed calibration; does not close |
| B8 | EGT-Revolution-OS | empirical/atomic-clock-proof.pdf:49-50 | the B_res field is "defined as the constant required to generate the CCA" | definition by calibration target |
| B9 | EGT-Revolution-OS | empirical/atomic-clock-proof.pdf:38-42 | IEN-CsF1 residual offset "approximately" 38 times 10^(-15) | external measurement cited; differs from the anchor used |
| B10 | EGT-Revolution-OS | code/cs_rb_verify.py:96-98 | "DOES NOT CLOSE": B_res does not generate the anchor, gives about 68 times 10^(-29), about 13 + 7/10 orders low; "The anchor is asserted, not derived" | prior null, confirmed |
| B11 | EGT-Revolution-OS | code/cs_rb_verify.py:103-104 | the two EGT papers contradict each other on IEN-CsF1 (a small budget against the anchor residual) | internal conflict |
| B12 | EGT-Revolution-OS | hardware/README.md:23-24 | the RM3100 array is designed to be sensitive to a signal component at the B_res level; "Not claimed" that such a signal has been detected | no detection |
| B13 | EGT-Revolution-OS | code/cr_mesh/teensy_rm3100/RM3100_WIRING.md:117-118 | not the B_res floor; the RM3100 floor is about nT, about a million times coarser | instrument limit |
| B14 | EGT-Revolution-OS | code/teensy_ads1256/egt_counts_to_ft.py:298-300 | B_res is far below the noise floor; the experiment detects statistical patterns in noise, not B_res directly | instrument limit |
| B15 | EGT-Revolution-OS | predictions/verification-matrix.md:35 | prediction 20, hardware, B_res resonance, status OPEN | OPEN prediction |
| B16 | EGT-Revolution-OS | theory/two_rocks_core_derivation_2026-12-08.md:281 | the B_res bridge to A_EGT is unproven; no derivation connects them | OPEN HINGE (bridge) |
| B17 | EGT-Revolution-OS | code/cr_mesh/BASELINE_2026-08-29.md:64 | B_res in fT, "the floor" | EMPIRICAL INPUT (PEDIGREE) |
| B18 | claude-memory | QUARANTINE_REGISTRY.md:181 | the claim that B_res is validated, confirmed, calibrated or pinned by the IEN-CsF1 result does NOT close and is WITHDRAWN (2026-10-06, corrected across 14 downstream files); B_res stays a postulate with its exact-value origin OPEN | canon ruling |
| B19 | claude-memory | canon_egt_two_postulates.md:77-79 | FLOOR postulate, the inverse-amplification floor; identified as the intergalactic filament field (about 10 fT, order of magnitude); exact-value origin OPEN | SUPPLIED (INTERNAL EXTRA) |
| B20-B21 | claude-memory | egt_canonical_anchor.md:27, 44 | B_res as the ultramagnetic resonance field that anchors the amplification; the coil as an inverse amplifier pulling readings down to the B_res floor | SUPPLIED (INTERNAL EXTRA) |
| B22-B23 | claude-memory | the connector note (path in t146u rows B22-B23):52-55, 99 | the 2025 originals do not contain B_res as a value; it was calibrated later against the IEN-CsF1 clock; it "dropped out" of the Pioneer summation | pedigree: later calibration; originals not reachable |
| B24 | claude-memory | the connector note (path in t146u row B24):243-246 | fails by hand: quadratic Zeeman at B_res gives about 68 times 10^(-29) against the anchor, off by about 13 + 7/10 orders | prior null |
| B25 | claude-memory | physics/theory/project_egt_origin_story.md:52 | "Applying the twist, B_res fell out" | narrative; no computation |
| B26 | claude-memory | physics/theory/project_egt_audit_2026-07-17.md:32 | B_res listed as a measurement tied to Levi 2004 | superseded by the 2026-10-06 withdrawal |
| B27 | claude-memory | egt_proven_coupling_canon.md:23 | three-rock loop held a stable phase sum near a quarter turn through B_res: circular mean, concentration and count reported | MEASURED phase record; low-magnitude regime, no field value in fT |
| B28 | claude-memory | LEDGER_COILS_READONLY.md:33 | B_res in fT | sealed canon listing |
| B29 | AxionResonanceLabs/Alex-Verus | alex_verus_kernel.py:52 | code constant in femtotesla | code constant |
| B30 | box /workspace/proposals | egt_auger_hadronic_scale.tex:20 | B_res in fT | EMPIRICAL INPUT (PEDIGREE) |

## 2. Conflicting values and claims

- The value itself is stable: every source gives 1209776/100000 fT. No conflicting numeric value found.
- Validation conflict: README.md:33 and README.md:45 still say it matches Levi IEN-CsF1; code/cs_rb_verify.py:96-98 and claude-memory QUARANTINE_REGISTRY.md:181 say the match does not close and is withdrawn. Exact arithmetic (exact_check.out): the quadratic Zeeman shift at B_res = 680543 times 10^(-33), against the claimed anchor 368 times 10^(-16); the ratio = 540745 times 10^8 (about 13 + 7/10 orders). The field that would give the anchor is 889613/10000 nT. EJECTED.
- Origin conflict: "derived from the EGT factors" (egt-main.tex:52) against "defined as the constant required to generate the CCA" (atomic-clock-proof.pdf:49) against "fell out" of the twist (origin story:52) against "dropped out" of the Pioneer summation (connector:99) against "calibrated later" against the IEN-CsF1 clock (connector:54-55). None gives steps.
- CCA value conflict: 368 times 10^(-16) used as the anchor, against "approximately" 38 times 10^(-15) in the same paper (atomic-clock-proof.pdf:42), against the small budget noted in cs_rb_verify.py:103-104.
- Unit slip: theory/egt-main.pdf eq (3) prints B_res over the A_EGT integer form as 30094/1000 fT; the exact value is 3009393035/10^11 aT, that is 3009393035/10^14 fT, a factor of 1000 off in the unit. EJECTED as written (unit); the value of B_res is unaffected. B_res over the kernel prefactor = 1209776/100 fT = 1209776/100000 pT, as printed.

## 3. Derivation status from the base postulates

- No derivation of B_res from P1 to P6 plus the mechanism exists in any location searched by t146u. egt-main.tex:52 claims "derived from the EGT factors" and shows only the value. ASSERTED.
- No bridge from A_EGT to B_res (two_rocks_core_derivation:281; core_rebuild_open_hinges_2026-12-17.md:50). OPEN HINGE.
- The floor postulates produce counts, not a magnetic field in tesla; a field unit would need a supplied conversion. No such conversion is written.
- The only claimed external validation, the Levi IEN-CsF1 match, is EJECTED by the Zeeman arithmetic and withdrawn in claude-memory on 2026-10-06.

Status: EMPIRICAL INPUT (PEDIGREE), pedigree absent on the measured side: no raw measurement file, the only claimed external validation is withdrawn, and no bench reaches fT.

## 4. Missing for a full pedigree

1. Raw measured data: none. No file records a measured field at or near the B_res value.
2. Derivation steps: none; the "derived from the EGT factors" claim has no steps.
3. External anchor: the Levi 2004 validation is withdrawn; the CCA numbers disagree inside the papers (the anchor, the approximate residual in the same paper, and the small budget noted in cs_rb_verify.py; see section 2).
4. Instrument: the RM3100 floor is about nT (RM3100_WIRING.md:117); the ADS1256 chain reports B_res far below its noise floor (egt_counts_to_ft.py:298). A counts-to-fT conversion exists (egt_counts_to_ft.py) but is labeled uncalibrated theoretical for B_res (line 278).
5. Units: fT is given in prose sources, not in egt-constants.json.
6. Originals: the 2025 source folder is not reachable from the box.

## 5. Label Ledger (B_res record)

| # | claim | label |
|---|---|---|
| 1 | B_res = 1209776/100000 fT | EMPIRICAL INPUT (PEDIGREE), pedigree absent on the measured side |
| 2 | Two Rocks mechanism and P1 to P6 | SUPPLIED (BASE POSTULATE) |
| 3 | B_res as FLOOR postulate, exact-value origin OPEN (canon 2026-10-06) | SUPPLIED (INTERNAL EXTRA) |
| 4 | Canon listings and inverse-amplifier interpretation | SUPPLIED (INTERNAL EXTRA) |
| 5 | Origin narratives (twist; Pioneer summation; later clock calibration) | SUPPLIED (INTERNAL EXTRA), no data file |
| 6 | Three-rock phase record in a low-magnitude regime | MEASURED (no field value in fT) |
| 7 | Levi IEN-CsF1 validation of B_res | EJECTED (withdrawn 2026-10-06; README still carries it) |
| 8 | theory/egt-main.pdf eq (3) printed unit for B_res over the A_EGT integer form | EJECTED (unit) |
| 9 | B_res "derived from the EGT factors" (egt-main.tex:52) | ASSERTED (no derivation shown) |
| 10 | B_res "defined as the constant required to generate the CCA" (atomic-clock-proof.pdf:49) | ASSERTED (definition by a withdrawn target) |
| 11 | A_EGT to B_res bridge | OPEN HINGE |
| 12 | Verification-matrix prediction 20 (B_res resonance) | OPEN HINGE (status OPEN in source) |

Ledger: 0 DERIVED, 1 SUPPLIED (BASE POSTULATE), 3 SUPPLIED (INTERNAL EXTRA), 1 EMPIRICAL INPUT (PEDIGREE), 1 MEASURED, 0 EXTERNAL-POSTULATE-UN-REBUILT, 2 OPEN HINGE, 2 EJECTED, 2 ASSERTED. The ASSERTED rows are claims made by sources with no steps; none is asserted by this record.

## Bottom Line

B_res is EMPIRICAL INPUT (PEDIGREE) with a stable value and no measured pedigree. The Levi match and the eq (3) unit are EJECTED. The A_EGT to B_res bridge is an OPEN HINGE.

## Filing Notes

- No label from the t146u audit changed. No new calculations; every number above is carried from the t146u audit, restated as an exact fraction or integer power of ten.
- Dead end carried from t146u: the Levi anchor, killed by the Zeeman arithmetic.
- Hardware: the ADS1256, read_bench.py and coil hardware were not touched; code files were cited only as text read by the t146u audit.
