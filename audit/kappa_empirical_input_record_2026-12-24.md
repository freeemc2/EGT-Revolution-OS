# kappa Empirical Input Record (t147u, 2026-12-24)

Collective EGT / Two Rocks framework record. This files the kappa part of the t146u empirical-inputs audit (2026-12-23, local folder egt_audit/empirical_inputs_audit_2026-12-23) as a sealed, labeled record. Companion records: audit/a_egt_empirical_input_record_2026-12-24.md and audit/b_res_empirical_input_record_2026-12-24.md. Existing files are untouched.

Source of the record: AUDIT_empirical_inputs.md sections 1, 4 and 6 and empirical_inputs_locations.csv in the t146u audit folder, with exact_check.out; t146u seal sha256 3397fea77998cf6a898e638960545a7f12349d30e0319e4c92b6a077d6f727f0. Repo state at the t146u audit and at this filing: origin/main 5c6040d.

Hygiene note: this record carries no banned symbol or decimal literal. Source values are named by their constant or written as exact fractions of the values already given in the t146u audit (the recorded kappa value is 6370/10000). The verbatim quotes are in the local t146u audit, table rows K1 to K20.

Base layer for "derivation from base postulates": the Two Rocks mechanism (two hands of non-negative integer counts, the emptying merge) plus P1 to P6 (code/two_rocks_silicon.py lines 7 to 12). Both are SUPPLIED (BASE POSTULATE).

## 1. Sources (pedigree-bearing locations)

The CSV holds 548 kappa hit lines across 201 distinct repo/file locations (196 distinct paths); 100 of those lines are marked NOT A CLAIM and carry no pedigree. Homonyms excluded from kappa claims by t146u: cumulant ratios (theory/cylinder_oscillation_2026-12-14.md), a prime-spacing constant (theory/prime_spacing_cr_kernel.tex:65), and the 2/Hc Fourier coefficient of a square wave (code/teensy_ads1256/egt_counts_to_ft.py:175). Pedigree-bearing lines, with the constant named in place of the recorded value:

| # | source | path:line | content | label |
|---|---|---|---|---|
| K1 | EGT-Revolution-OS | theory/egt-main.tex:47-48 | the total amplification is the product of the Hilbert space transformation (T squared) and the geometric coupling constant kappa; three-factor A_EGT = abs(C) squared (classical) times T squared times kappa | ASSERTED; quarantined path |
| K2 | EGT-Revolution-OS | theory/egt-main.tex:49 | the A_EGT factor is only achieved with kappa about the recorded value; kappa is "an emergent property of the geometric phase deficit" (quarter turn) | ASSERTED |
| K3 | EGT-Revolution-OS | README.md:35 | kappa about the recorded value, a "geometric coupling constant", asserted in the papers as axiomatic but not derived from first principles | source itself: not derived |
| K4 | EGT-Revolution-OS | theory/README.md:24 | kappa derivation listed as an open problem: introduced but not derived from prior building blocks | open problem stated by source |
| K5 | EGT-Revolution-OS | code/cr_mesh/BASELINE_2026-08-29.md:64 | kappa at the recorded value | EMPIRICAL INPUT (PEDIGREE) |
| K6 | EGT-Revolution-OS | code/derive_triadic_force.py:7 | kappa at the recorded value, about 2/Hc | code constant |
| K7 | EGT-Revolution-OS | code/derive_triadic_force.py:59 | flagged assumption: coupled force proportional to kappa times the drive function times the coil area | ASSERTED use |
| K8 | EGT-Revolution-OS | code/derive_geometry_spines.py:13 | kappa set equal to 2/Hc, "the coil coupling constant already in canon" | candidate identification |
| K9 | EGT-Revolution-OS | code/derive_geometry_spines.py:35-36 | internal consistency note: the coil kappa = 2/Hc = the full-wave mean of abs(cos), and the half-turn density is half that | candidate |
| K10 | EGT-Revolution-OS | code/derive_geometry_spines.py:4-5 | honest rule: separate "matches numerically" from "is derived"; a hunted integral is a candidate | source's own limit |
| K11 | EGT-Revolution-OS | code/EGT_cosmology_check_FINDINGS.md:69 | full-wave mean of abs(cos) over one full turn (kappa family), marked derived | DERIVED average; identity with kappa is the candidate |
| K12 | EGT-Revolution-OS | theory/core_rebuild_open_hinges_2026-12-17.md:51 | kappa: EMPIRICAL INPUT (PEDIGREE) by rule, repo pedigree purely algebraic, and even that does not close | prior audit |
| K13 | EGT-Revolution-OS | theory/level8_sphere_2026-12-10.md:127 | the A_EGT to B_res bridge and kappa remain open hinges | prior record |
| K14 | claude-memory | canon_egt_two_postulates.md:84-85 | kappa about the recorded value, the three-factor, the qubit Hilbert dimension and the 256 Hc/2 form, all quarantined; traced to AI-generated Python | quarantined |
| K15 | claude-memory | physics/theory/egt_rework_status.md:93 | kappa as an A factor; kappa = 2/Hc stands where used (geometric phase deficit), but not as a factor in A_EGT | candidate accepted where used; not as an A factor |
| K16 | claude-memory | the provenance note (path in t146u row K16):49-51 | elegant-looking math, including kappa as a fudge factor, bolted on as a post-hoc story | provenance account |
| K17 | claude-memory | QUARANTINE_REGISTRY.md:157 | kappa about the recorded value as an A factor remains quarantined | canon ruling |
| K18 | claude-memory | CANON_CONSTITUTION.md:21 | kappa about the recorded value | sealed canon listing |
| K19 | claude-memory | the connector note (path in t146u row K19):43 | no bolt-ons: kappa, 128 Hc and the qubit dimension are absent from the originals | pedigree: absent from originals |
| K20 | bot attachments | cleanup log line 139 | egt-main.tex:49 marked for strike | cleanup log |

## 2. Conflicting values and claims

- Value: the recorded value 6370/10000 (egt-main.tex:49, README:35, BASELINE:64, CANON_CONSTITUTION:21) against 2/Hc = 636619772368/10^12 (derive_geometry_spines.py:13, EGT_cosmology_check_FINDINGS.md:69, egt_rework_status.md:93). Difference 38022763/10^11; relative 597260/10^9. Not equal.
- Role conflict: kappa as a factor producing A_EGT (egt-main.tex:48-49) against quarantined "as an A factor" (QUARANTINE_REGISTRY.md:157) against "stands where used (geometric phase deficit)" (egt_rework_status.md:93) against a force coefficient (derive_triadic_force.py:59).
- Status conflict: t136u lists kappa as EMPIRICAL INPUT (PEDIGREE); claude-memory quarantines it as a bolt-on. Recorded; not reconciled.

## 3. Derivation status from the base postulates

- No derivation of kappa from P1 to P6 plus the mechanism. Status: none.
- The only candidate closed form, 2/Hc = the mean of abs(cos) over one full turn, is DERIVED as an average but not derived as kappa; the source calls such matches candidates (derive_geometry_spines.py:4-5). The numeric mismatch with the recorded value remains.
- The phase-deficit tie (egt-main.tex:49) gives no formula. ASSERTED.
- Status: EMPIRICAL INPUT (PEDIGREE) by rule, with an algebraic pedigree only, and that pedigree does not close. No measurement of kappa exists anywhere searched.

## 4. Missing for a full pedigree

1. Raw measured data: none.
2. Derivation steps: none from the base postulates; no formula from the phase deficit.
3. Definition: kappa has no operational definition tied to a measurable quantity.
4. Value: the recorded value against 2/Hc is unresolved.
5. T in the three-factor: undefined, so the three-factor cannot fix kappa either.

## 5. Label Ledger (kappa record)

| # | claim | label |
|---|---|---|
| 1 | kappa about 6370/10000 | EMPIRICAL INPUT (PEDIGREE), algebraic pedigree only, does not close |
| 2 | Two Rocks mechanism and P1 to P6 | SUPPLIED (BASE POSTULATE) |
| 3 | 2/Hc = mean of abs(cos) over one full turn | DERIVED (as an average; identity with kappa not derived) |
| 4 | kappa = 2/Hc identification (derive_geometry_spines.py; egt_rework_status.md:93 where used) | ASSERTED candidate (numeric mismatch) |
| 5 | kappa as "emergent property of the geometric phase deficit" (egt-main.tex:49) | ASSERTED (no formula) |
| 6 | Three-factor use of kappa (egt-main.tex:48) | ASSERTED (quarantined; T undefined) |
| 7 | Force-coefficient use (derive_triadic_force.py:59) | ASSERTED (flagged assumption) |
| 8 | Quarantine of kappa as a bolt-on (claude-memory) | SUPPLIED (INTERNAL EXTRA), canon ruling |
| 9 | kappa derivation and value, recorded value against 2/Hc | OPEN HINGE |

Ledger: 1 DERIVED, 1 SUPPLIED (BASE POSTULATE), 1 SUPPLIED (INTERNAL EXTRA), 1 EMPIRICAL INPUT (PEDIGREE), 0 MEASURED, 0 EXTERNAL-POSTULATE-UN-REBUILT, 1 OPEN HINGE, 0 EJECTED, 4 ASSERTED. The ASSERTED rows are claims made by sources with no steps; none is asserted by this record.

## Bottom Line

kappa is EMPIRICAL INPUT (PEDIGREE) with an algebraic pedigree only, and that pedigree does not close: the candidate 2/Hc is DERIVED as an average, but its identity with kappa is not derived and the two values differ. The kappa derivation and value are an OPEN HINGE.

## Filing Notes

- No label from the t146u audit changed. No new calculations; every number above is carried from the t146u audit, restated as an exact fraction.
- Dead end carried from t146u: kappa = 2/Hc, killed by the recorded mismatch and by the absence of a tie to the base postulates.
