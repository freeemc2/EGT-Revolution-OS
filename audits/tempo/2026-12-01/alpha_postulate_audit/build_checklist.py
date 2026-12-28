#!/usr/bin/env python3
"""Builds audit_checklist.md and audit_checklist.csv from one row list (so they cannot disagree). Numbers quoted here are recomputed by alpha_audit_numbers.py."""
import csv
ROWS = [
# (group, postulate, role, class, label, source, step, remains)
("g-2", "QED as the theory of the electron: Lorentzian d=3 spacetime, U(1) gauge field, massless photon, Dirac g=2, renormalizability, on-shell charge e at q²→0, expansion in α/π",
 "Supplies the function a_e(α) that is inverted to get α",
 2, "predicted",
 "Fan et al. 2023 (arXiv:2209.13084, Eq.7) ✔ read; PDG 2026 §10.3.1 ✔ (Thomson-limit definition); own hinge ledger maxwell_reduction/maxwell_reduction_and_alpha.md §5 rows 1,2,8,9,10 ✔",
 24, "No function to invert: a measured frequency ratio has no link to α. Geometry must supply a spacetime, a U(1) connection and one dimensionless coupling (ledger hinges 1, 2, 8)"),
("g-2", "QED series coefficients: C2=½ (A1⁽²⁾), C4 closed form with π², ln2, ζ(3), C6 (analytic), C8 (891 diagrams, numerical), C10 (12,672 diagrams, numerical)",
 "Terms of a_e = ΣC₂ₙ(α/π)ⁿ. At CODATA α: 1.16e-3, −1.77e-6, 1.48e-8, −5.6e-11, 4.1e-13. The C10 term is ≈3× the 1.3e-13 measurement error",
 2, "predicted",
 "Aoyama et al. 2012 (arXiv:1205.5368) ✔ Eq.5, abstract; CODATA 2022 ✔ (A1⁽¹⁰⁾=6.08(16), was 6.675(192) in 2018); Fan ✔ (two C10 evaluations differ, cause not understood); PDG 2026 ✔ (re-evaluation moves 1/α to …163(15)). C4 formula checked numerically by me. Schwinger 1948, Petermann/Sommerfield, Laporta–Remiddi, Laporta 2017, Volkov 2019 ✘ not read",
 18, "Dirac g/2=1 exactly: a_e and its 1.16e-3 size unconstrained; the coupling-to-moment relation must come from geometry"),
("g-2", "Mass-dependent (m_e/m_μ, m_e/m_τ), hadronic (HVP, HLbL) and electroweak terms",
 "Adds ≈4.5e-12 to a_e (my residual after the mass-independent sum; the terms themselves not evaluated by me), ≈35× the 1.3e-13 error. Hadronic part needs R-ratio / lattice data",
 2, "measured + predicted",
 "Aoyama 2012 ✔ (m_e/m_μ=4.83633166(12)e-3, m_e/m_τ=2.87592(26)e-4, Eq.4); Fan ✔ (cites hadronic [30–32], weak [33–36]); PDG 2026 ✔ (HVP re-evaluation); the cited primary papers ✘ not read",
 17, "Electron-loop-only series; muon, tau, hadron and W/Z sectors (more measured masses and couplings) must be derived or dropped; a ≈4e-12 mismatch then shows"),
("g-2", "Measured cyclotron and spin frequencies: one-electron Penning trap, g/2 = 1 + ν_a/ν_c, QND magnetic bottle, field drift 2 ppb/day",
 "The measured number: g/2 = 1.00115965218059(13) (0.13 ppt)",
 2, "measured",
 "Fan 2023 ✔ Table 1 (stat 0.29, cyclotron broadening 0.94, cavity 0.90, nuclear paramagnetism 0.12, anomaly power shift 0.10, field drift 0.09; ×1e-13)",
 14, "A frequency ratio ν_a/ν_c ≈ 1.16e-3 with no theory of its size"),
("g-2", "Line-shape and cavity-shift models: thermal-axial-motion cyclotron line, Gaussian broadening, anomaly line; renormalized cavity shift for an assumed perfect cylinder with chosen Q_TE, Q_TM",
 "Convert resonances to ν̄_c, ν̄_a. The cavity shift is the only correction to raw data; these two give 0.94e-13 and 0.90e-13 of the 1.3e-13 total. Cyclotron line shape disagrees with its own prediction (unmodelled 200 Hz field noise)",
 2, "fitted",
 "Fan 2023 ✔ (text, Table 1, Fig.3–4); Brown 1985 Ann. Phys. 159, 62 and Brown–Gabrielse 1982/85 ✘ not read",
 13, "Uncorrected line centres with a model-dependent shift (size not stated in the text I read)"),
("recoil", "Recoil observation equation α² = (2R∞/c)(m_At/m_e)(h/m_At), i.e. h/m(X) = [A_r(e)/A_r(X)]·[cα²/2R∞]",
 "Turns a recoil frequency into α without the QED series; δα/α = ½ of each fractional uncertainty",
 2, "predicted",
 "Parker et al. 2018 (arXiv:1812.04130; Science 360, 191) ✔ intro; CODATA 2022 ✔ §I.2.6",
 19, "h/m_At (matter-wave recoil) with no link to the Rydberg energy; α² must come from geometry"),
("recoil", "Rydberg constant R∞ from H/D spectroscopy (1S–3S, 2S–8D …) with bound-state QED, nuclear-size and recoil corrections",
 "Gives cα²/2R∞ in the observation equation (known to 0.006 ppb). Hartree energy E_h = α²m_ec² = 2R∞hc, so H theory itself contains α (coupling handled inside the CODATA least-squares fit; not traced)",
 2, "measured + predicted",
 "CODATA 2022 ✔ §III (1S–3S MPQ vs LKB 2.1σ apart; proton-radius puzzle 2.8σ; expansion factor 1.7 on H data); Parker ✔ (0.006 ppb)",
 16, "A hydrogen frequency scale; α² cannot be separated from m_e"),
("recoil", "Mass ratios m_At/m_e: A_r(⁸⁷Rb), A_r(¹³³Cs) from AME2020; A_r(e) from ω_s/ω_c of ¹²C⁵⁺ and ²⁸Si¹³⁺ via bound-electron g-factor theory",
 "Converts h/m_At to h/m_e (<0.1 ppb). The recoil route therefore also uses QED (bound-state g-factor): it is not QED-free",
 2, "measured + predicted",
 "CODATA 2022 ✔ §I.2.5–I.2.6 and A_r text; Parker ✔ (<0.1 ppb); AME2020 ✘ not read",
 15, "h/m_At with no electron-mass scale"),
("recoil", "Interferometer phase and Bloch-oscillation model: Ramsey–Bordé Bragg geometry, Φ = 16n(n+N)ω_rT − 2nω_mT, null at ω_m = 8(n+N)ω_r, ω_r = ħk²/2m, Bloch oscillations add ±2Nħk",
 "Maps the measured null of ω_m to ħ/m. Φ ≈ 1e6–1e7 rad (n=5, N=125–200, T=5–80 ms) so a 1e-10 result needs the phase model right to ≈1e-3 rad out of 1e7 rad",
 2, "measured",
 "Parker 2018 ✔ Eq.1, Fig.2; Morel et al. 2020 (Nature 588, 61) abstract/INSPIRE/PubMed only ✘ methods and Extended Data not read; Estey et al. 2015 ✘ not read",
 12, "Raw atom-recoil frequency with no phase-to-h/m model"),
("recoil", "Recoil systematics and line-shape models: Gouy phase, acceleration gradient, laser frequency, beam alignment, diffraction-phase Monte Carlo, light shifts, index of refraction, speckle, thermal motion, parasitic interferometers",
 "Parker's listed corrections total −4.58(12) ppb ≈ 23× the final 0.20 ppb (Gouy −2.60, gradient −1.79). The 2011 Rb result was superseded (2020 value ≈3 ppb smaller) after unrecognized systematics were found",
 2, "fitted",
 "Parker 2018 ✔ Table 1; CODATA 2022 ✔ §I.2.6; Morel 2020 error budget ✘ not read",
 11, "Uncorrected h/m with raw α shifted by ≈4.6 ppb: a single 'raw' α is not defined at 1e-10"),
("recoil", "Cs–Rb disagreement and the combination into 137.035999177(21)",
 "Rb 137.035999206(11) vs Cs 137.035999046(27): 1.6e-7 apart (1.17 ppb, 5.5σ, origin not understood); a_e route 137.035999166(15). The recommended value is a least-squares combination of a_e, Rb and Cs (133 inputs, χ² 109.6→44.2 with expansion factors 1.7 and 2.5). PDG: 'not advisable to combine'",
 2, "fitted",
 "PDG 2026 §10.3.1 ✔; CODATA 2022 ✔ §I.2.12 (which data carry the 2.5 factor: not checked); NIST value page ✔; Morel ✔ abstract; Parker ✔",
 10, "Three incompatible numbers (…046, …166, …206): any geometric α is to be compared with a range, not a point"),
("QED", "QED cross-section formulas (tree-level ∝α²: Thomson, Compton, Bhabha) and their radiative corrections",
 "Not used in the a_e or recoil extraction. They carry α in scattering data (LEP L3/OPAL saw running in Bhabha) and fix what 'α at scale Q' means",
 2, "predicted",
 "PDG 2026 §10.3.1 ✔ (LEP running); the formulas themselves are textbook and ✘ not sourced here",
 21, "No scattering observable; the Thomson limit still defines α(0)"),
("QED", "Running of α: α(Q²) = α(0)/(1−Δα); Δα_had⁽⁵⁾(M_Z)=0.02783(6) from e⁺e⁻ R-ratio data plus pQCD; 1/α̂(M_Z)=127.930(8); on-shell definition at the Thomson limit with charge universality",
 "Says which α: 137.036 is defined at q²→0, 127.930 at M_Z (ratio 1.0712). A geometric number must name its scale",
 2, "measured + fitted",
 "PDG 2026 §10.2–10.3 ✔",
 20, "A scale-free constant that contradicts a 7 % scale dependence unless geometry also gives a running law"),
("units", "SI 2019: h, e, c (and Δν_Cs) fixed exactly; α = e²/(2cε₀h)",
 "α becomes a pure measurement of ε₀ (equivalently μ₀); kg and A are defined through h and e",
 2, "n/a (convention)",
 "BIPM SI Brochure 9th ed. v4.01 ✔; BIPM SI FAQ Q21 ✔",
 23, "α itself is unit-independent; only the route to μ₀, ε₀ is lost"),
("units", "μ₀ = 2αh/(e²c), ε₀ = 1/(μ₀c²), Z₀ = μ₀c",
 "In SI-2019 μ₀, ε₀, Z₀ are computed from the measured α (u_r = 1.5e-10 each). μ₀ = 1.25663706127e-6 N A⁻² = 4π·1e-7·(1−1.3e-10). My check returns the input α exactly",
 3, "measured (via α)",
 "BIPM SI Brochure App.2 ✔; NIST CODATA μ₀ page ✔; alpha_audit_numbers.py §5",
 22, "Nothing independent: no μ₀ is measured, so it cannot be a second check on α"),
("Wyler", "Wyler 1969/1971: α from volumes of bounded symmetric domains (type IV D5 and its Shilov boundary), a sphere-to-ball volume ratio, domain radius set to 1, prefactor 9/8π⁴ and a ¼ power",
 "Closed form 1/α = 137.036082448 (+0.608 ppm, 3965σ of CODATA). Choice of domain, unit radius and the volume-to-coupling map are inserted, not forced",
 2, "fitted (by selection; whether tuned: unverified)",
 "MathWorld 'Wyler's Constant' ✔ (secondary; cites C. R. Acad. Sci. Paris 269 A743 (1969), 271 186 (1971); Robertson PRL 27, 1545 (1971): 'no known reason for setting the radius equal to one'); Adler FERMILAB-PUB-72/059-T ✔ abstract only; Wyler's papers ✘ not read",
 9, "Nothing: Wyler adds no premise to the standard extraction; stripping removes a candidate answer"),
("EGT", "Quadratic X² − 137X + 402 = 0 (roots 3 and 134; 3 + 402/3 = 137)",
 "Appears to produce 137 from 402 and 3. For any target T, X² − (T + 402/T)X + 402 = 0 has T as a root (T=7 → 7, 57.43; T=137.035999177 → 137.035999177, 2.9335). CIRCULAR, never a derivation",
 3, "fitted",
 "maxwell_reduction/maxwell_reduction_and_alpha.md §4.3 ✔ (own); alpha_audit_numbers.py §3; origin = Brian's earlier task text, no file in the searched repos contains it (0 hits)",
 1, "Nothing: 402 = 3×134 is arithmetic"),
("EGT", "λ chain: λ = (α/4π)√(m_e/M_Pl); λ = 0.001 'selected'",
 "Claimed tie of the C(r) prefactor to α. Evaluates to 3.757e-15 vs 1e-3 used (11.4 orders low) and contains α, so cannot derive it",
 3, "predicted (fails)",
 "paper_convergence/empirical_convergence_of_EGT_constants.md table C6 ✔ (own); claude-memory physics/theory/project_egt_audit_2026-07-17.md L20 ✔; EGT-Revolution-OS theory/six-constants-origin.md §1 ✔ ('selected')",
 2, "λ = 0.001 as a free chosen number"),
("EGT", "Measured α hard-coded in EGT code, next to 'alpha = 1/3' (the C(r) attenuation) in many scripts",
 "Any EGT prediction calling α_fs presupposes it; the name collision invites reading α=1/3 as the fine-structure constant",
 3, "measured (input)",
 "EGT-Revolution-OS code/atomic_clock_differential.py L14 (α_fs=1/137.035999), code/quantum_from_Cr.py L43, code/atomic_clock_Cr.py L24, code/derive_gravity_from_Cr.py L453 ('36 OOM α_EM/α_G gap not bridged') ✔; claude-memory retracted/137x.md and QUARANTINE_REGISTRY.md id rejected-alpha-137-numerology ✔",
 3, "Rename; no α enters the EGT chain except one hard-coded input"),
("EGT", "A_EGT → B_res = 12.09776 fT bridge: 'B_res derived from the EGT factors' (no formula); PDF eq.(3) B_res/λ and B_res/402; u_min calibrated to the target",
 "Anchors the amplification; README claims an independent match to Levi 2004. B_res/λ = 12097.76 pT is a division; B_res/402 = 30.094 aT (PDF prints fT); 7·u_min⁴ is set to 12.09776 and 'constant under refinement' is true by construction. Quadratic Zeeman at B_res: 6.8e-28 vs 3.68e-14 needed (5e13×)",
 3, "fitted",
 "theory/egt-main.tex L53 and egt-main.pdf eq.(3) ✔; README.md L33, L45 ✔; AxionResonanceLabs_two_rocks_universe.py L70–76 ✔; claude-memory physics/theory/derivation_aegt_402_connector.md L233–258 ✔ (validation does not close), provenance_aegt_402_origin.md ✔; Levi 2004 ✘ not read",
 4, "A bare 12.09776 fT with no derivation and no confirmed independent measurement"),
("EGT", "κ ≈ 0.6370 'Quantum Geometric Coupling Constant' in A_EGT = |C|²·T²·κ",
 "Needed to reach 402.3; then T² = 92.88 is required. With κ = 2/π and T = 8π/|C| the product is exactly 128π, so the three factors collapse to one. κ is +0.060 % above 2/π",
 2, "fitted",
 "theory/egt-main.tex L47–49 ✔; theory/README.md L24 ✔ (not derived); claude-memory physics/theory/egt_rework_status.md L89, L93 ✔; provenance_aegt_402_origin.md L50 ✔ ('fudge factor')",
 5, "2/π (the π/2 phase deficit) as a bare number; the 0.060 % excess is unexplained"),
("EGT", "A_EGT ≈ 402.3 (five values: 402, 402.163, 402.2, 402.3, 128π = 402.1239); D = 16×16 = 256 from 'lattice spacing 0.5', times π/2 'path-integral measure'",
 "Scale 'ladder rung'; feeds ℓ_EGT, B_res and the quadratic. README's '402.3 = 128π − δ, δ=0.1239' is wrong arithmetic (128π − 0.1239 = 402.000)",
 2, "fitted",
 "theory/egt-constants.json ✔; README.md L32 ✔; theory/six-constants-origin.md §6 ✔; AxionResonanceLabs_two_rocks_universe.py L50–58 ✔; claude-memory physics/theory/egt_rework_status.md L84–93, L152 ✔; provenance_aegt_402_origin.md ✔; TEM-5 table C4–C5 ✔",
 6, "A number ≈ 402 with no derivation; 128π only if 256 and π/2 are accepted"),
("EGT", "ℓ_EGT = √(ħc/(A_EGT·B_res)) ≈ 1.15e-20 m ('≈700 ℓ_P')",
 "Used as a hadronization cutoff in an Auger draft and as M = ħc/ℓ = 17.2 TeV in a g−2 hunt. As written it evaluates to 8.0615e-8 in m^(3/2)A^(1/2), not a length. The valid √(ħ/(eAB)) = 1.163e-2 m. 1.15e-20 m is 7.1e14 ℓ_P, not 700 (700 ℓ_P = 1.13e-32 m). No derivation in any searched repo",
 2, "asserted (no derivation)",
 "proposals/egt_auger_hadronic_scale.tex L23, L43–50 (draft, not in a repo) ✔; proposals/ell_egt_search/REPORT.md (2026-11-11) ✔; my rg over EGT-Revolution-OS (HEAD 50ee451), claude-memory (45a10cc), axion/AxionResonanceLabs clones: 0 hits; clones shallow, GitHub code search returned incomplete results (control query also 0) so remote not confirmed",
 7, "Nothing: the claim never entered a derivation chain"),
("EGT", "C(r) = λ(1+2r)e^(−r/3)e^(iφ): coefficients 2, 1/3, λ, φ; r_opt = 2.5; Two Rocks merge (cardinalities only)",
 "Canon operator and stated source of every EGT constant; ∂C/∂r=0 gives r_opt = (ab−1)/a (calculus once a,b are chosen). Origins are 'minimal tuning', post-hoc mappings. Not a Coulomb kernel; implies a photon mass far above the bound at lab scale (my ledger)",
 2, "fitted",
 "theory/six-constants-origin.md ✔; theory/egt-core-reduction.md ✔; theory/egt-main.tex L27–38 ✔; own maxwell_reduction §3, §5 ✔",
 8, "Two distinguishable objects and one many-to-one merge: counts only; nothing selects 137 (maxwell_reduction §3.1)"),
("geometry", "Pure-geometry factors in every formula: π, 2π (ħ=h/2π, α/π), 4π (solid angle in e²/4πε₀ħc), 8π/3 (Thomson), √2, φ",
 "Fixed numbers that carry no choice. They are the only class-1 content: forced O(1) constants, none near 137 or 1/137",
 1, "derived",
 "geometry_alpha/geometry_alpha_derivation.md §2–3, §7 ✔ (own; scripts geometry_numbers.py, geo_int_count.py); Lindemann/Euclid textbook ✘ not sourced here",
 25, "This is the floor, kept to the end. Nothing selects α from it: the 'which ratio is α' criterion is external (TEM-7 §7)"),
]
CLS = {1: "1 derived from geometry", 2: "2 assumption carried forward", 3: "3 circular (presupposes target)"}
HDR = ["#", "Postulate / input", "Role in the extraction", "Class", "Data label", "Source (✔ read, ✘ not read)", "Strip step", "What remains to re-derive if stripped"]
def esc(s): return s.replace("|", "\\|")
counts = {k: sum(1 for r in ROWS if r[3] == k) for k in (1, 2, 3)}
steps = sorted(r[6] for r in ROWS); assert steps == list(range(1, 26)), steps
with open("audit_checklist.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["#", "Group"] + HDR[1:])
    for i, r in enumerate(ROWS, 1): w.writerow([i, r[0], r[1], r[2], CLS[r[3]], r[4], r[5], r[6], r[7]])
md = []
md.append("# Audit checklist: every postulate behind α = 1/137.035999177, traced to its origin (TEM-8)\n")
md.append("**Status.** Read-only audit, no repo file modified, nothing committed. Draft for Brian. All numbers are recomputed by `alpha_audit_numbers.py` (output `alpha_audit_numbers.out`); the table is generated by `build_checklist.py`, which also writes `audit_checklist.csv` (UTF-8 with BOM, opens in Excel).\n")
md.append("**Class legend.** 1 = derived from geometry with no free parameters. 2 = assumption carried forward (from standard physics, or asserted in the EGT canon, not derived). 3 = circular input that presupposes the target (contains α, or is calibrated to the target value). **Data label:** measured, predicted (theory/formula), fitted (tuned, selected or model-corrected), or n/a for conventions. **Source marks:** ✔ I read the cited text this session; ✘ I did not read it (named only because another source I read cites it).\n")
md.append("**Strip order.** Steps 1–8: circular and unsupported EGT inputs (nothing is lost by removing them). Step 9: Wyler (a candidate answer, not a premise). Steps 10–13: the measurement-model layer (combination, systematics, phase and line-shape models). Steps 14–19: measured inputs and theory terms. Steps 20–23: scale and unit conventions. Step 24: the QED framework. Step 25: pure geometry, kept as the floor.\n")
md.append("| " + " | ".join(HDR) + " |\n|" + "---|" * len(HDR))
for i, r in enumerate(ROWS, 1):
    md.append("| " + " | ".join([str(i), esc(r[1]), esc(r[2]), str(r[3]), esc(r[4]), esc(r[5]), str(r[6]), esc(r[7])]) + " |")
md.append("\n## Class counts\n")
md.append(f"Class 1: **{counts[1]}** (row 25 only). Class 2: **{counts[2]}**. Class 3: **{counts[3]}** (rows 15, 17, 18, 19, 20). Total {len(ROWS)}.\n")
md.append("Row 25 is class 1 but supplies no α: it is the set of forced O(1) constants. No row is a class-1 derivation of α.\n")
md.append("## What the table shows\n")
md.append("1. **The standard extraction has no geometric premise that selects α.** Both measurement routes (a_e series, atom recoil) are class-2 stacks: a QED/atomic theory, measured frequencies and masses, and model corrections.\n"
          "2. **The recoil route is not QED-free.** The electron mass ratio comes from bound-electron g-factors (CODATA §I.2.6) and R∞ from hydrogen theory containing α; stripping QED (row 1) removes both routes, not just the a_e one.\n"
          "3. **The quoted value is a combination.** 137.035999177(21) is a least-squares blend of three mutually tense inputs (rows 11, 2–5); the Cs–Rb gap alone is 1.6e-7, eight times the CODATA uncertainty.\n"
          "4. **μ₀ and ε₀ are α re-expressed** (row 15): citing them as an independent measurement is circular.\n"
          "5. **EGT side:** every α-adjacent EGT input (rows 17–24) is either circular (3) or an unsupported assertion (2). ℓ_EGT is dimensionally not a length and has no derivation in any searched file (row 23).\n")
md.append("## Cross-reference to the earlier ledger\n")
md.append("`maxwell_reduction/maxwell_reduction_and_alpha.md` §5 hinge ledger (16 rows) maps here as: hinge 1 (d=3), 2 (causal structure), 8 (U(1)) → row 1; 5 (α) → rows 2–15; 6 (μ₀, ε₀) → row 15; 14 (running) → row 13; 13 (m_e) → rows 3, 8; 15–16 (r*, λ) → rows 18, 24. Hinges 3, 4, 7, 9–12 (ħ, e, photon mass, monopoles, linearity, manifold, signed charge) are folded into rows 1 and 14.\n")
md.append("## Sources actually read this session\n")
md.append("- **Repos (local read-only snapshots):** freeemc2/EGT-Revolution-OS HEAD 50ee451 (2026-11-15; theory/egt-main.tex, egt-main.pdf, egt-core-reduction.md, six-constants-origin.md, egt-constants.json, theory/README.md, README.md, code/ grep); freeemc2/claude-memory HEAD 45a10cc (2026-11-30; MEMORY_physics.md, egt_canonical_anchor.md, physics/theory/{derivation_aegt_402_connector,egt_rework_status,provenance_aegt_402_origin}.md, QUARANTINE_REGISTRY.md, retracted/137x.md); AxionResonanceLabs clones under /workspace/lEGT_hunt (two_rocks_universe.py, 2_Rocks, others by grep). Both main clones are shallow (1 commit), so git-history search was not possible; GitHub code search returned incomplete results (a control query for 12.09776 returned 0), so the remote was not confirmed.\n"
          "- **Standard references:** Fan et al. arXiv:2209.13084 ✔ (journal ref PRL 130, 071801 (2023) confirmed via APS/INSPIRE records); Aoyama et al. arXiv:1205.5368 ✔; Parker et al. Science 360, 191 (arXiv:1812.04130) ✔ full text; CODATA 2022 (Mohr et al., arXiv:2409.03787) ✔ partial: the fetched text stops before the α section, so the value 137.035999177(21) was confirmed from the NIST constants page and PDG 2026 §10.3.1; PDG 2026 EW review ✔ (search excerpts); BIPM SI Brochure ✔ (excerpts), SI FAQ ✔, NIST μ₀ ✔.\n"
          "- **Not fully checked:** Morel et al. 2020 (Nature 588, 61): abstract and index records only, methods and error budget ✘; Wyler 1969/1971 ✘ (MathWorld and Adler abstract only); Levi et al. 2004 ✘; Schwinger, Petermann/Sommerfield, Laporta–Remiddi, Laporta 2017, Volkov 2019, AME2020, Brown 1985 ✘; Planck length value used in the ℓ_EGT check is quoted from memory (the conclusion does not depend on it: 1.15e-20 m is 14 orders above 700 ℓ_P).\n")
md.append("## Files\n")
md.append("`/workspace/egt_audit/alpha_postulate_audit/`: `audit_checklist.md`, `audit_checklist.csv`, `alpha_audit_numbers.py` / `.out`, `build_checklist.py`, `refs/parker2018.txt` (text of the paper, for line lookups).\n")
open("audit_checklist.md", "w", encoding="utf-8").write("\n".join(md))
print("classes", counts, "rows", len(ROWS))
