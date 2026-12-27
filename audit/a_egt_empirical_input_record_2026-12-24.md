# A_EGT Empirical Input Record (t147u, 2026-12-24)

Collective EGT / Two Rocks framework record. This files the A_EGT part of the t146u empirical-inputs audit (2026-12-23, local folder egt_audit/empirical_inputs_audit_2026-12-23) as a sealed, labeled record. Companion records: audit/b_res_empirical_input_record_2026-12-24.md and audit/kappa_empirical_input_record_2026-12-24.md. Existing files are untouched.

Source of the record: AUDIT_empirical_inputs.md sections 1, 2, 5 and 6, empirical_inputs_locations.csv and exact_check.out in the t146u audit folder; t146u seal sha256 3397fea77998cf6a898e638960545a7f12349d30e0319e4c92b6a077d6f727f0. Repo state at the t146u audit and at this filing: origin/main 5c6040d.

Hygiene note: this record carries no banned symbol or decimal literal. Source values are named by their constant or written as the exact fractions already given in the t146u audit (for example the canon value recorded in theory/egt-constants.json line 2). The verbatim quotes are in the local t146u audit, table rows A1 to A48 and L1 to L7.

Base layer for "derivation from base postulates": the Two Rocks mechanism (two hands of non-negative integer counts, the emptying merge) plus P1 to P6 (code/two_rocks_silicon.py lines 7 to 12). Both are SUPPLIED (BASE POSTULATE).

## 1. Sources (pedigree-bearing locations)

The CSV holds 1415 A_EGT hit lines across 296 distinct repo/file locations (282 distinct paths); 281 of those lines are marked NOT A CLAIM (numeric coincidences in raw data, base64 or pattern matches) and carry no pedigree. Pedigree-bearing lines, with the constant named in place of the recorded value:

| # | source | path:line | content | label |
|---|---|---|---|---|
| A1 | EGT-Revolution-OS | theory/egt-constants.json:2 | the value stored under the key "A_EGT" (the canon value); no units, no source | EMPIRICAL INPUT (PEDIGREE) |
| A2 | EGT-Revolution-OS | README.md:32 | amplification A_EGT, about the canon value, written as an equality with 128 Hc minus a small offset, "large-N holographic scaling" | value EMPIRICAL INPUT (PEDIGREE); equality EJECTED |
| A3 | EGT-Revolution-OS | theory/six-constants-origin.md:53-55 | integer amplification factor, about 128 Hc; introduced on 2025-10-25 as a universal scaling factor; the small offset called the residual mismatch | ASSERTED origin; history SUPPLIED (INTERNAL EXTRA) |
| A4 | EGT-Revolution-OS | theory/egt-main.tex:48 | three-factor: A_EGT = abs(C) squared (classical) times T squared times kappa | ASSERTED; path quarantined 2026-10-06 |
| A5 | EGT-Revolution-OS | theory/egt-main.tex:51 | A_EGT about the canon value | EMPIRICAL INPUT (PEDIGREE) |
| A6 | EGT-Revolution-OS | theory/egt-main.tex:55 | the canon factor is the "unavoidable output" of the geometric constants moderated by kappa | ASSERTED |
| A7 | EGT-Revolution-OS | theory/egt-main.pdf:91-94 (pdftotext lines) | eq (11): A_EGT = abs(C) squared maximum over the squared prefactor, set equal to the canon value | EJECTED |
| A8 | EGT-Revolution-OS | code/cr_mesh/BASELINE_2026-08-29.md:64 | A_EGT, B_res and kappa listed together | EMPIRICAL INPUT (PEDIGREE) |
| A9 | EGT-Revolution-OS | theory/two_rocks_core_derivation_2026-12-08.md:57-58 | had the factor been derived it would be 128 Hc, not the canon value; result: not derived from the 256 Hc/8 path, quarantined | prior null |
| A10 | EGT-Revolution-OS | theory/two_rocks_core_derivation_2026-12-08.md:64 | the canon value is kept as a supplied canon value with no derivation path in that paper | SUPPLIED (INTERNAL EXTRA) |
| A11 | EGT-Revolution-OS | the Dec 9 recalculation note (path in t146u row A11-A13):9 | the canon value "was a flat-frame fitting artifact, the true value is" 128 Hc "from the two-sphere overlap" (quoting the supplied correction) | canon value FITTED (flat frame); two-sphere origin SUPPLIED (INTERNAL EXTRA) |
| A12 | EGT-Revolution-OS | the Dec 9 recalculation note (path in t146u row A11-A13):34 | the overlap count 1024 of two closed shells is supplied; it reduces to a count (32 times 32) only with two inputs that are themselves supplied | SUPPLIED (INTERNAL EXTRA) |
| A13 | EGT-Revolution-OS | the Dec 9 recalculation note (path in t146u row A11-A13):140 | RC-4: the README offset has the wrong sign and size; it is the fractional part of 128 Hc | EJECTED equality |
| A14 | EGT-Revolution-OS | theory/level8_sphere_2026-12-10.md:127 | the README equality is not derived: 128 = 2^7 needs a supplied count, Hc is ejected, and the offset is outside the allowed inputs | not derived |
| A15 | EGT-Revolution-OS | lightning-equalization/kilogram-loop.md:63-64 | A_EGT = 8 from the flat-frame quarter-turn phase step alone, no fitted constants; A_EGT = 16 from the quarter-turn doubled | conflicting values 8 and 16; 16 SUPPLIED (INTERNAL EXTRA) |
| A16 | EGT-Revolution-OS | code/derive_gravity_from_Cr.py:454 | "bridged by A_EGT" equal to the integer form | EMPIRICAL INPUT (PEDIGREE), integer form |
| A17 | EGT-Revolution-OS | theory/core_rebuild_open_hinges_2026-12-17.md:49 | A_EGT: EMPIRICAL INPUT (PEDIGREE); no measurement file in the repo | prior audit |
| A18 | EGT-Revolution-OS | audit/yang_mills_decay_record_2026-12-22.md:31 | A_EGT, B_res and kappa remain EMPIRICAL INPUT (PEDIGREE) with incomplete derivation pedigrees | prior record |
| A19 | EGT-Revolution-OS branch tempo/audits-2026-12-01 | audits/tempo/2026-12-01/alpha_postulate_audit/audit_checklist.csv:23 | A_EGT about the canon value, five values listed, labeled fitted; 128 Hc only if 256 and the half-turn are accepted | prior audit: FITTED |
| A20-A28 | claude-memory | the connector note (path in t146u rows A20-A28):19, 29, 36, 70-73, 74-80, 93-99, 107, 126-129, 330-331 | A = transfer rate over connectivity strength; the simulation ratio; "the exact number" claim; the ratio ruled a tautology; three rounded numbers left unsealed (the simulation ratio, the amplitude column, the canon value); Pioneer summation narrative; working "NOT yet pinned to one file"; galactic-frequency over Hubble-rate candidate 3991/10, demoted; neither A_EGT nor B_res has a sealed closed-form derivation | see section 3 |
| A29-A31 | claude-memory | the provenance note (path in t146u rows A29-A31):39-40, 44-45, 83 | dropped out of an EM-to-gravity argument, called the foundational postulate; the generating Python was AI-generated, version unknown; discovery phase used NASA and NIST data | narratives SUPPLIED (INTERNAL EXTRA); no data file |
| A32-A33 | claude-memory | canon_egt_two_postulates.md:66-69, 83 | CONNECTOR postulate, integer form; the exact fractional part is OPEN and the canon value "is a round"; 128 Hc called a coincidental post-hoc fit, quarantined | SUPPLIED (INTERNAL EXTRA) |
| A34 | claude-memory | egt_canonical_anchor.md:26 | canon value restored 2026-10-06 as a scale-ladder property; forward and inverse ladder checks; inverse compared with the bench leg-1 mean | SUPPLIED (INTERNAL EXTRA) |
| A35 | claude-memory | QUARANTINE_REGISTRY.md:157 | the number is restored to canon as a scale-ladder property; the derivation paths stay quarantined (three-factor, lock-index 128 Hc, information-geometry 2^8 Hc/2) | canon ruling |
| A36-A37 | claude-memory | LEDGER_COILS_READONLY.md:33; CANON_CONSTITUTION.md:21 | sealed canon listings of A_EGT with B_res and kappa | SUPPLIED (INTERNAL EXTRA) |
| A38-A40 | claude-memory | physics/bench/bench_aegt_nlock_coiltest_2026-10-05.md:27, 38, 44 | leg-1 magnitude mean 25/10000; amplitude floor-pinned at the firmware least count; the lock-index path neither confirmed nor falsified, pending bench | MEASURED bench record; underpowered null |
| A41 | claude-memory | physics/theory/project_egt_origin_story.md:44 | the amplification "fell out" on the evening of 2025-10-25 | narrative |
| A42-A44 | claude-memory; AxionResonanceLabs 2_Rocks, two_rocks_universe.py | project_egt_audit_2026-07-17.md:30; lidomas_gap_paradox.md:29; README.md:10 | 2^7 Hc, 256 Hc/2, and D Hc/2 forms, all equal to 128 Hc | quarantined paths |
| A45-A46 | AxionResonanceLabs/EGT_Anchor; freeemc2/Axion | README.md:7; egt_kernel_v56_2.cpp:23 | canon value as a code or README constant | EMPIRICAL INPUT (PEDIGREE) |
| A47 | box /workspace/proposals | egt_auger_hadronic_scale.tex:38-41 | A_EGT = 2^8 Hc/2, about 128 Hc, "about" the canon value in prose | quarantined path; outside any repo |
| A48 | freeemc2/Playground | grok-memory/archive/tempo/2026-12-09.jsonl | conversation record of the recalculation order that ca1ddb9 implemented | conversation archive |

## 2. Conflicting values and claims

Values recorded (exact_check.out):

| value as written in sources | exact form | where |
|---|---|---|
| canon value | 400 + 23/10 | egt-constants.json:2, README.md:32, BASELINE:64, canon files |
| integer form | the integer form of A_EGT | canon_egt_two_postulates.md:66, derive_gravity_from_Cr.py:454 |
| simulation ratio | 400 + 2163/1000 | connector note:29 |
| simulation amplitude column | 400 + 22/10 | connector note:24 |
| 128 Hc = 2^8 Hc/2 = 1024 Hc/8 | 400 + 21238596595/10^10 (written 400 + 2124/1000 in the Auger draft) | recalculation note, AxionResonanceLabs repos, Auger draft |
| rounded 128 Hc | 400 + 212/100 | project_egt_audit_2026-07-17.md:30 |
| phase-step readings | 8 and 16 | kilogram-loop.md:63-64 |

Differences recorded by t146u (exact_check.out):
- canon value minus 128 Hc = 176140340506/10^12 (relative 43783331/10^11).
- simulation ratio minus 128 Hc = 3914034051/10^11 (relative 973246/10^10).
- simulation ratio minus canon value = -(1/10 + 37/1000), negative.
- amplitude column minus simulation ratio = -37/1000.

Conflicts of claim:
1. Value: canon value (canon, constants file) against the simulation ratio ("the exact number", connector note line 36, itself not sealed, lines 74 to 80) against 128 Hc (two-sphere recalculation, ca1ddb9) against the amplitude column. Recorded as RC-5 in ca1ddb9 line 141; not resolved by any later file. OPEN HINGE.
2. Origin: universal scaling factor (six-constants-origin.md:55) against EM-to-gravity argument (provenance:39) against Pioneer charged-particle summation (connector:93-99) against 2025 simulation (connector:21-29) against 128 Hc, 2^8 Hc/2 and 1024 Hc/8 (quarantined or supplied) against three-factor (quarantined) against scale-ladder rung (anchor:26).
3. Status wording: canon says the value "stays a POSTULATE" (QUARANTINE_REGISTRY.md:189); the standing rule t136u says EMPIRICAL INPUT (PEDIGREE). Both mean not derived; recorded, not reconciled.
4. README.md:32 equality: 128 Hc minus the stated offset = 4019999596595/10^10, not the canon value; and 128 Hc minus the canon value = -176140340506/10^12, so the offset has the wrong sign. EJECTED, confirmed by t146u.
5. The quadratic in the canon value appears in the repo only in statements that it is circular (for example theory/two_rocks_core_derivation_2026-12-08.md:294). It is CIRCULAR, because it returns any target as a root, and is not a derivation. It is not reproduced here.

## 3. Derivation status from the base postulates

- No file derives A_EGT from P1 to P6 plus the two-hand mechanism. Searched by t146u: all repos and branches in its section 0. Status: none.
- eq (11), theory/egt-main.pdf lines 91 to 94: by eqs (8) to (10) on the same page, the ratio is 36 e^(-5/3) = 679952170215/10^11, not the canon value; canon value over that ratio = 59165926/10^6. EJECTED (internal mathematical falsehood).
- Three-factor, egt-main.tex:48: T is never defined. With kappa as recorded, the implied T squared = 928821449199/10^10, inside (92, 93). With A = 128 Hc and kappa = 2/Hc, T squared = 928969285398/10^10 = (8 Hc)^2 over abs(C) squared, so T = 8 Hc over abs(C) returns exactly 128 Hc, as recorded in claude-memory physics/theory/egt_rework_status.md:89, which calls the decomposition a reparameterization, not three independent factors. ASSERTED; quarantined path.
- 128 Hc paths (2^7 Hc, 2^8 Hc/2, 1024 Hc/8): the arithmetic is DERIVED; the counts 128, 256 and 1024 and the weight Hc/8 are SUPPLIED (INTERNAL EXTRA) (ca1ddb9 lines 31 to 34); quarantined in claude-memory.
- Simulation ratio: the recorded rate over the recorded strength equals the simulation ratio exactly, but the relation is definitional (connector:70-73, ruled a tautology), the arrays are recordings of prior runs, and the result is configuration-dependent. Not a derivation. The source scripts are not in any searched location.
- Scale ladder: the logarithm base the canon value of the ladder target = 235874/10^4 + 2/10^6; base 128 Hc = 23589125/10^6; both round to 2359/100, so the ladder does not select between the values (ca1ddb9 line 60). Interpretation SUPPLIED (INTERNAL EXTRA).
- Bench: inverse of the canon value = 2485707184/10^12; leg-1 mean 25/10000 (MEASURED, firmware magnitude units, floor-pinned, bench record line 27); ratio 100575/10^5. This compares with a floor-pinned first look and is not a measurement of A_EGT; the run says it could not see an amplification (line 38).
- Large-body threshold: theory/oriented_binder_successor_2026-12-22.md and theory/reservoir_2026-12-22.md found no floor-selected threshold at A_EGT.

Status: EMPIRICAL INPUT (PEDIGREE). Pedigree partial: recorded simulation outputs (secondhand, scripts absent), narratives without data files, one floor-pinned bench comparison.

## 4. Missing for a full pedigree

1. Raw data: the 2025 simulation scripts and run outputs are not in any searched repo; only the copied arrays in the connector note exist. Brian's machines, where the originals would be, were not reachable from the box.
2. Raw data: the NASA/NIST data set said to underlie the Pioneer charged-particle summation (connector:94; provenance:83) is not located; the connector note line 107 says the working is not yet pinned to one file.
3. Derivation steps: none from P1 to P6 to any of the values.
4. Exact value: which of the canon value, the simulation ratio, 128 Hc or the amplitude column is the value, and why; the fractional part is OPEN (canon_egt_two_postulates.md:69).
5. Units and dimension: A_EGT is used as a dimensionless amplification (its inverse as a ratio) and as an area in step-squared units in the sphere reading (ca1ddb9 line 149, H-3); no source fixes the dimension. This matters for ell_EGT (section 5).
6. Bench: a mapping from a coil observable to A_EGT (positive control), which the bench record says is missing (line 39).

## 5. ell_EGT (bridge length built from A_EGT and B_res)

- The only written statement of the formula, ell_EGT = square root of (the reduced Planck constant times the light-propagation ratio, divided by A_EGT times B_res), about 115 times 10^(-22) m, is in box /workspace/proposals/egt_auger_hadronic_scale.tex lines 22 to 24 and 43 to 50, outside any repo. No working is given. ASSERTED.
- The written formula evaluates in SI units to 8061503157/10^17 with units m^(3/2) A^(1/2) for A = 128 Hc (t146u exact_check.out). It is a length only if A_EGT carries units of area; no source assigns that in the formula.
- "about 700 times the Planck length" is false: the stated length is 71152138/10^8 Planck lengths. EJECTED on arithmetic alone.
- Status: ASSERTED (no derivation anywhere searched). Not EJECTED as a whole, because the dimensional failure depends on A_EGT being dimensionless, and that dimension is an OPEN HINGE. Prior records: theory/two_rocks_core_derivation_2026-12-08.md:283, the Dec 9 recalculation note (path in t146u row A11-A13):151, Dec 1 audit checklist line 24, ell_egt_search/REPORT.md:9-15.

## 6. Label Ledger (A_EGT record)

| # | claim | label |
|---|---|---|
| 1 | A_EGT value (canon value, simulation ratio, 128 Hc, integer form; unfixed) | EMPIRICAL INPUT (PEDIGREE), pedigree partial |
| 2 | Two Rocks mechanism and P1 to P6 | SUPPLIED (BASE POSTULATE) |
| 3 | r_opt = 5/2 unique maximum of P4 | DERIVED |
| 4 | 128 Hc = 2^8 Hc/2 = 1024 Hc/8 | DERIVED (arithmetic) |
| 5 | Counts 128, 256, 1024 and weight Hc/8 in the 128 Hc paths | SUPPLIED (INTERNAL EXTRA) |
| 6 | Scale-ladder interpretation of the canon value | SUPPLIED (INTERNAL EXTRA) |
| 7 | A_EGT as CONNECTOR postulate, fractional part open (canon 2026-10-06) | SUPPLIED (INTERNAL EXTRA) |
| 8 | Origin narratives (scaling factor 2025-10-25; EM to gravity; Pioneer summation) | SUPPLIED (INTERNAL EXTRA), no data file |
| 9 | Canon value as a flat-frame fitting artifact (recalculation note line 9; Dec 1 audit) | FITTED |
| 10 | Bench leg-1 mean 25/10000, floor-pinned | MEASURED (not a measurement of A_EGT) |
| 11 | README.md:32 equality with 128 Hc minus the offset | EJECTED |
| 12 | theory/egt-main.pdf eq (11) | EJECTED |
| 13 | ell_EGT "about 700 times the Planck length" | EJECTED |
| 14 | Three-factor (egt-main.tex:48) | ASSERTED (quarantined; T undefined) |
| 15 | "unavoidable output" (egt-main.tex:55) | ASSERTED |
| 16 | six-constants-origin holographic large-N origin | ASSERTED (no steps) |
| 17 | ell_EGT formula and stated value | ASSERTED (no derivation) |
| 18 | Exact value of A_EGT | OPEN HINGE |
| 19 | Dimension of A_EGT (ratio or area) | OPEN HINGE |
| 20 | ell_EGT dimensional status, conditional on 19 | OPEN HINGE |
| 21 | A_EGT to B_res bridge | OPEN HINGE |

Ledger: 2 DERIVED, 1 SUPPLIED (BASE POSTULATE), 4 SUPPLIED (INTERNAL EXTRA), 1 EMPIRICAL INPUT (PEDIGREE), 1 FITTED, 1 MEASURED, 0 EXTERNAL-POSTULATE-UN-REBUILT, 4 OPEN HINGE, 3 EJECTED, 4 ASSERTED. The ASSERTED rows are claims made by sources with no steps; none is asserted by this record.

## Bottom Line

A_EGT is EMPIRICAL INPUT (PEDIGREE) with a partial pedigree and no derivation from the base postulates. Its exact value and its dimension are OPEN HINGE. The README equality and eq (11) are EJECTED.

## Filing Notes

- No label from the t146u audit changed. No new calculations; every number above is carried from the t146u audit, restated as an exact fraction.
- Dead ends carried from t146u: the simulation ratio (killed as a tautology by the connector note itself, lines 70 to 73, and by configuration dependence); eq (11) (killed by arithmetic); the 128 Hc paths (arithmetic holds, counts supplied, quarantined).
