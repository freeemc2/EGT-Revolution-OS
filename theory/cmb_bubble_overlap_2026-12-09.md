# CMB Bubble-Overlap Hypothesis — count-only (2026-12-09)

Labels: **[derived]** = follows by stated math from stated inputs, checked numerically (count_rule_out.txt; key numbers reproduced below); **[supplied]** = given input (premise, published or measured value, canon operator, supplied ring); **[asserted]** = stated without derivation, or a stated choice.
Counting convention (sealed): the framework has counts only. Where a conventional term is a time-based quantity, it is replaced by a transfer count, crossing count, harmonic index or ratio of counts. Time is a chosen reference count on transfers (same class as the cesium count) [supplied standing rule]; the speed of light c is a defined conversion, meters per cesium count, not a physical speed [supplied standing rule].
Repo base: freeemc2/EGT-Revolution-OS `83039cc` (path absent on main at push). Supersedes the unpushed v1 draft (seal 53adaf03, SHA-256 bd9c02cd…a0f3).

## 0. Seal
Sealed before the v1 draft or any file was re-read for this revision.

| Item | Value |
|---|---|
| File | SEALED_ASSUMPTIONS.md (box: /workspace/egt_audit/cmb_bubble_overlap/v2/) |
| SHA-256 | `feda63eea1bef59d06141f984bba0e4d809a542310eaf959d465e31fbd1adf4b` |
| Sealed | 2026-12-09 05:43:26 EST |

Sealed contents, summarized: the instruction text and standing rule verbatim; replacement rules; "fully infiltrated" = N_complete = 64 completed transfers at the contact patch; the counting rule for K with ε = 0.05 and a 3σ peak criterion; 2.725 K as a supplied dimensional hinge; no sealed numeric prediction unless it follows from counts. §3 and §4 reproduce the definitions.

## 1. Hypothesis (supplied premise, verbatim)
"If everything else is spherical, the universe is a sphere. The CMB is not a remnant of an explosion of our sphere — it is the touching/overlapping of other universe-spheres upon ours. The spectrum should contain the exact number of other spheres that are fully infiltrated into ours without destroying it, readable as harmonics — the same bubble-overlap rule as solar-to-solar, galaxy-to-galaxy throughout the galactic web, scaled to the universal layer."

Labels, line by line:
1.1 "If everything else is spherical, the universe is a sphere." [supplied]. The two-rock axiom does not derive a sphere (two_rocks_core_derivation_2026-12-08.md:166: "The content is [asserted]. No step in this paper derives a sphere…").
1.2 "The CMB is not a remnant of an explosion of our sphere." [asserted].
1.3 "It is the touching/overlapping of other universe-spheres upon ours." [asserted].
1.4 "The spectrum should contain the exact number of other spheres that are fully infiltrated … readable as harmonics." [asserted]. Operational definitions are in §3 and §4 and are themselves asserted choices.
1.5 "The same bubble-overlap rule as solar-to-solar, galaxy-to-galaxy … scaled to the universal layer." [supplied]. The overlap hypothesis stands as stated.

## 2. Recorded anywhere?
**No.** Search at `83039cc` of theory/, code/ and claude-memory (`0753184`) for CMB, 2.725, microwave background, multiverse, other universe, universe sphere, bubble, overlap, infiltrat, harmonic: no text states the CMB as overlap or touching of other universe-spheres, or CMB harmonics counting spheres. [measured search result]

Near-misses. Lines containing a time-based quantity are paraphrased under the standing rule and marked "paraphrased".
- `code/cosmic_em_gravity.py:135-138` (paraphrased): the CMB temperature input T_CMB = 2.7255 K and an energy-density formula built on it, which uses supplied SI constants including the defined conversion c [supplied]. A standard input, no overlap reading.
- `code/cosmic_em_gravity.py:282` and Part 2 at :1107-1108 (paraphrased): the dimensionless ratio of CMB energy density to baryon energy density is 1.111e−3, labeled "[derived; CANNOT MOVE]" in the script. It is arithmetic on supplied SI inputs (some are time-based reference conversions, not reproduced here); the value is unchanged; the spherical phase step does not enter. [supplied-input arithmetic]
- `code/cosmic_em_gravity.py:474`: "CMB shows no net rotation (< 10^-9 rad anisotropy)".
- `code/cosmic_em_gravity.py:505-560`: PART 6 "THE BUBBLE — does Local Group touch Virgo?" with a three-scale table. Run output: Solar ratio 0.892 YES; Galactic 0.256 MAYBE; Cosmic 0.102 **NO**; "GAP: 12.6 Mpc". [derived from supplied distances; the meter is the defined conversion]
- `code/cosmic_em_gravity.py:614`: "THE BUBBLE ALWAYS REACHES TOWARD THE NEIGHBOR. … Cosmic: zero-velocity surface (1.7 Mpc) + Virgo virial (near-touch)".
- `code/cosmic_em_gravity.py:647-648`: "the SAME structure (r_opt at transition, observer at phase balance, bubbles touching) repeats at AU, kpc, and Mpc scales." [asserted]
- `code/universe_circuit.py:219` (paraphrased): the isotropy of the CMB is attributed to a matched network that distributes uniformly. An isotropy reading, not an overlap or count reading.
- `code/EGT_cosmology_check_FINDINGS.md:45-46`: "the CMB *temperature* (2.725 K) is NOT derived here; it is used as input." Also `cm/journal/2026-09.md:727`.
- `cm/journal/2026-09.md:717`: an assignment note to convert CMB/Big Bang to EGT; no result located.
- `theory/spherical_promotion_2026-12-08.md:36`: two shells of radius 32, centers 62 apart, depth 1, lens surface 4π·32·1 = 402.12 [supplied geometry; arithmetic derived]. An overlap geometry with a dimensionless output.
- `theory/two_rocks_core_derivation_2026-12-08.md:123`: "The overlap rule at the floor between adjacent counts produces 2^n − 1". An overlap of counts, not of universe-spheres.

## 3. "Fully infiltrated" as a count
Definitions (sealed):
- **Contact patch** = the set of shell positions where a neighbor sphere's shell coincides with ours: the lens cap of two overlapping shells. The supplied geometry is two shells of radius 32 with intrusion depth 1 (the quarter-turn radius), lens area 4π·32·1 = 402.12 [supplied; arithmetic derived].
- **Completed transfer** = one merge E(A,B) = (A∪B, ∅), one count [supplied canon operator]. A transfer either completes or it does not [supplied].
- **Fully infiltrated:** sphere j is fully infiltrated when N_complete(j) = **64** completed transfers have registered at its contact patch, one per ring step across a full phase closure: ρ = 0 → 4, φ = πρ/2 = 0 → 2π, Δρ = 1/16, 32 steps per half-cycle [supplied ring; 64 steps derived: 4/(1/16)]. The choice of 64 as the threshold is [asserted] (a choice, not derived).
- Alternatives recorded, not used: N_complete = 1024 (32 × 32 pairings, supplied ring pairings) and N_complete = M_n = 2^n − 1 (the patch's closed set, supplied finite closed set).
- **Without destroying ours:** counts only accumulate; the axiom has no count-removal operation [derived from the axiom list; Maxwell strip induction file]. So no infiltration can lower our count M [derived]. Whether infiltration changes our floor is [asserted].
- N_complete is a count of completed transfers; nothing else enters.

## 4. Counting rule for K (number of overlapping spheres)
Axis: the angular power spectrum is indexed by the multipole ℓ, an integer count of nodes around the sphere; [derived: ℓ is a count]. Harmonic index m of a family = round(ℓ_i/ℓ_base).
Rule (sealed; peak criterion and tolerance are [asserted] choices):
1. Peak = a local maximum of the angular power spectrum with prominence ≥ 3σ of the quoted uncertainty.
2. Order peaks ascending by ℓ. The lowest unassigned peak ℓ_b is a base.
3. Peak ℓ_i belongs to the base's family if r = ℓ_i/ℓ_b has m = round(r) ≥ 2 and |r − m| ≤ ε, ε = 0.05.
4. Remove the family; the next lowest unassigned peak becomes the next base. Repeat until none remain.
5. F = number of families (integer). **K = F − 1** (the lowest base's family is our own sphere; each further family counts one overlapping sphere). Output is an integer count.
6. Degeneracy check (sealed): if every peak is its own family, K = (number of peaks) − 1 regardless of physics. A null with the same peak count and range is reported with any K.

Applications [derived arithmetic of the rule, not a prediction]:
- Supplied published peaks ℓ ≈ 220, 540, 810 [supplied]: ratios 540/220 = 2.4545, 810/220 = 3.6818, 810/540 = 1.5000; none is within ε of an integer ≥ 2. F = 3, **K = 2**.
- Null (20,000 draws, integer peaks uniform in [150, 1600), ε = 0.05) [derived]:
  - 3 peaks: P(K = 2) = 0.8416, P(K = 1) = 0.1530, P(K = 0) = 0.0054.
  - 5 peaks: P(K = 4) = 0.5636, P(K = 3) = 0.3522.
  - 8 peaks: P(K = 7) = 0.2027, P(K = 6) = 0.3694.
  So K = 2 from three non-harmonic peaks occurs in 84% of random three-peak sets. **The rule has no discriminating power on these three peaks.** [derived]
- Constructed demonstration (not data): peaks {220, 440, 660, 540, 1080} give families {220, 440, 660} and {540, 1080}, K = 1; peaks {220, 440, 660, 880} give K = 0. [derived]
- A pair ratio lands within ε of an integer ≥ 2 in about 9.5% of the ratio range [1, 10] (≈ 2ε = 10%). [derived]
- Only three peaks are supplied here; further published peaks exist but are not used. K for the full measured spectrum is not computed.

## 5. Spectral axis and the dimensional hinge
- The intensity spectrum is conventionally tabulated on a spectral axis labeled ν. In count terms that axis is a ratio of two counts: wave crossings per reference (cesium) count [supplied reference]. The shape of the blackbody law depends on one dimensionless variable x = hν/(k_B T), a ratio [supplied form: Planck law].
- Conversion of an observed spectrum to x needs the supplied constants h and k_B and the defined conversion c (meters per cesium count; not a physical speed) [supplied, not derived]. No claim below depends on those values.
- The shape maximum in x: solving 3(1 − e^(−x)) = x gives **x_peak = 2.82144** [derived; pure number from the supplied Planck form].
- The blackbody intensity spectrum has one smooth maximum and no discrete harmonic series in x [derived from the Planck form]. A harmonic family in x would appear as a distortion series; published distortion limits (COBE/FIRAS) bound it [supplied; numeric bound not quoted here].
- Angular axis: ℓ (§4). Only the peak positions as ℓ are used.
- **2.725 K [supplied measured value; the code carries 2.7255 K]:** an input, not derived. **Open dimensional hinge:** a temperature needs k_B and an energy reference, and an energy in SI units contains the cesium-count reference and the defined conversion c. Same class as the cesium count and the 60-unit sweep reference (two_rocks_core_derivation_2026-12-08.md:287, open item 8.4b) [derived: dimensional argument]. No derivation is attempted.

## 6. Connection to the band-overlap result (t81u)
From the band-overlap report of 2026-12-09:
- The bubble-overlap reading of the band is unrecorded in both repos. [measured search result]
- No band derivation exists; the 24-unit edge is an asserted gate on a drive axis that is a ratio to a chosen reference count. [asserted]
- The reading renames the hinge: bubble size, overlap depth and the map from ρ to the reference axis remain unknown. [derived]
- The earlier band-edge scan was null: no edge at 24; 0 of 579 rotation-line tests against 0 of 1,351 controls, Fisher p = 1.0. [measured]
**The universal-scale (CMB) version inherits all of these gaps** [derived]: no recorded lower-scale rule to inherit, no derivation of a count from overlap, unknown sphere radii and overlap depth, and a counting rule (§4) whose output on the supplied peaks is not distinguishable from a null.

## 7. What a test would need
- A measured peak list with uncertainties, so that the 3σ peak criterion (§4) can be applied; only three peak positions are supplied here.
- A null model fixed before the data: the rule's K compared against the random-peak null in §4 and against the standard-cosmology peak spacing for the same peaks (not computed here).
- A reason, from the counts, why a neighbor sphere should produce a harmonic family in ℓ. No such mapping exists in the record. [missing]
- A map from N_complete = 64 at a patch to a peak position or amplitude. [missing]
- Conversion of the intensity spectrum to x through the supplied hinge constants (§5).
**Predicted form:** none. No sealed numeric prediction follows from the counts. [missing]

## 8. Changes from v1 (seal 53adaf03) and why
All changes follow the instruction and standing rule above.
- Removed the section that compared peaks using a frequency-domain peak "≈ 160 GHz [derived from ν_peak = 2.821 k_B T/h]"; replaced by the dimensionless x_peak = 2.82144 (§5), because GHz and ν are rate terms.
- Removed the "Hz" labels in the band-overlap connection ("0–24 Hz", "24 Hz", "ρ→Hz scale (a chosen time reference)", "60 Hz sweep reference"); restated as a 24-unit edge on a reference-ratio axis and a "60-unit sweep reference".
- Removed the expansion-rate input (H_0) from the near-miss paraphrase of the CMB/baryon ratio, and the "c" in the energy-density and power-through-sphere formulas; the lines are paraphrased and c is named only as the defined conversion (meters per cesium count) [supplied].
- Removed "power" from the quoted isotropy line (universe_circuit.py:219); paraphrased.
- Removed "acoustic" as the label of the peaks (a wave/rate reading); the peaks are identified by ℓ only. Also removed "no timescale" and "no rate" negations, restated as count-only wording.
- Removed "frequency domain" and "frequency spectrum" as axis names (v1 §5); the axes are x (ratio of counts) and ℓ (count). §5 names ν once, as the conventional label of the replaced axis.
- Removed "the cesium second" (a duration unit) as the comparison class; now "the cesium count".
- Added: a sealed definition of "fully infiltrated" (N_complete = 64, asserted choice), a sealed discrete K rule with a null, the dimensional-hinge statement for 2.725 K with c as a defined conversion, and this section.
- Kept: the premise verbatim, the overlap hypothesis as asserted, no sealed numeric prediction, the near-miss list.

## 9. Record conflicts and open items
- **C1** `cosmic_em_gravity.py` Part 6 output lists the cosmic overlap as "**NO**" with "GAP: 12.6 Mpc", while item 3 at :614 reads "(near-touch)" for the same pair. Not reconciled.
- **C2** The cosmic-scale bubble comparison treats the Local Group and Virgo, not universe-spheres; the premise's spheres have no radius or count in the record.
- **C3** universe_circuit.py gives an isotropy reading and the FINDINGS file uses the CMB-measured matter density against 1/π; neither frames the CMB as an overlap, and neither as a remnant. No repo text found treats the CMB explicitly as a Big Bang remnant; `cm/journal/2026-09.md:717` records only an assignment.
- **C4** T_CMB 2.7255 K (code) vs 2.725 K (premise, FINDINGS:45): (2.7255/2.725)^4 − 1 = 7.3×10⁻⁴, below the three-digit precision of 1.111e−3 [derived].
- **C5** λ = 0.001 is [asserted] per regate 4c1f9a4; not used in any claim here.
- **C6** The 64-transfer threshold (§3) differs from the 1024-pairing alternative that ties the supplied ring to the 402 lens; both are recorded; neither is derived.
- Open: H1 sphere radii and overlap depth; H2 why a neighbor should produce a harmonic family in ℓ; H3 a null from standard cosmology; H4 temperature reference (k_B, energy count); H5 the defined conversion c (meters per cesium count) enters any Planck-law conversion; H6 the peak criterion (3σ) and tolerance (ε = 0.05) are choices.

---

## No-time strip (2026-12-09)

Everything above this line is byte-for-byte the d00d3ac text (SHA-256 `0d5bc37937cf0e648363c3ec419de40f822f6c283e9cf6f04b2df41c87899fb6`). This section is appended under the standing no-time rule. Rules sealed before any file read: SEALED_RULES.md (box: /workspace/egt_audit/no_time_strip/), SHA-256 `26b4676bd2a5f9688c9c9ab666743f4de04f72218cde38c90689276aadb55a2a`, 2026-12-09 05:49:44 EST. Protocol: `protocol/no_time_rule_2026-12-09.md`. Numbers: box `compute/rebuild_out.txt`.

Rule (verbatim): "Time is not a dimension, not a rate, not a duration. It is only a count of completed transfers. The speed of light is not a speed — it is a count ratio (length count over transfer count) and carries no independent physical content." If a result cannot be rebuilt without time, the missing count is named; no conversion is inserted.

Reference definitions used below [supplied: SI 2019, exact by definition]: Δν_Cs = 9 192 631 770 cesium crossings per second (defines the second); c = 299 792 458 m per second (defines the meter); h = 6.62607015×10⁻³⁴ J·s (defines the kilogram); k_B = 1.380649×10⁻²³ J/K (defines the kelvin). In count form the second is 9 192 631 770 cesium crossings, and c = 299 792 458 / 9 192 631 770 = 0.0326122557 m per cesium crossing, a count ratio [derived].

### NT-b1 The 2.725 K hinge — strip chain
| Step | Postulate it leans on | Strip | Count form | Label |
|---|---|---|---|---|
| T (kelvin) | temperature = mean energy per mode, k_B·T | the kelvin is defined by k_B in J | T enters only as k_B·T | supplied (definition) |
| k_B·T (joule) | energy reference J = kg·m²·s⁻² | the J needs kg (from h), m (from c) and s (from Δν_Cs) | k_B·T/h = a crossing count per second | derived |
| per second | the cesium second | s = 9 192 631 770 cesium crossings | θ_Cs = k_B·T/(h·Δν_Cs) = thermal crossings per cesium crossing | derived |
| c | — | c does not enter k_B·T/h | c absent from θ_Cs | derived |

Result [derived from supplied T and the exact SI definitions]:
- θ_Cs = k_B·T/(h·Δν_Cs) = **6.176663** thermal crossings per cesium crossing at T = 2.725 K (6.177796 at the code value 2.7255 K).
- Equivalently 1 K ≡ 2.266665 crossings per cesium crossing; h·Δν_Cs/k_B = 0.441177 K [derived; exact definitions].
- On a wavenumber (crossings per length) axis: θ_cm = k_B·T/(h·c) = 1.893970 per cm. Here c only converts the cesium count to a length count [derived].
- The only measured content of "2.725 K" is the position of the spectrum on the crossing axis relative to the cesium crossing count: θ_Cs = 6.1767. The kelvin, the joule, h and k_B are definitions [derived].

### NT-b2 The Planck form in counts
- Mode occupation n(x) = 1/(e^x − 1) is a count: photons per mode [supplied form: Planck law]. Here x = hν/(k_B·T) = (photon crossings per cesium crossing)/θ_Cs is a ratio of two crossing counts, and the cesium count cancels in x [derived].
- The peak of x³·n(x) is x = 2.82144 (§5) [derived]. Its crossing position is x_peak·θ_Cs = 17.4271 crossings per cesium crossing, or x_peak·θ_cm = 5.3437 per cm on the wavenumber axis [derived].
- c enters only the intensity normalization per area, per steradian and per spectral interval (2hν³/c²), and the conversion of a wavenumber or wavelength axis to a crossing axis. Neither enters x, n(x) or x_peak [derived].

### NT-b3 Per-occurrence status in this file (lines above the strip)
| Line(s) | Token | Status |
|---|---|---|
| 4 | "time-based quantity", c | stripped (sealed convention; c named as a count ratio) |
| 31, 33 | "time-based quantity", paraphrase notes | stripped (meta-text) |
| 32 | c in the paraphrased energy-density formula | stripped (named as the defined conversion; not used in any claim) |
| 75 | ν axis ("wave crossings per reference count") | rebuilt: ν → crossings per cesium crossing; x = ν/(k_B·T/h), with the cesium count cancelling (NT-b2) |
| 76 | "needs h, k_B and c" to convert to x | rebuilt: x needs only θ_Cs (k_B/h are definitions); c is needed only for a wavenumber axis or for intensity normalization (record conflict R1) |
| 29, 39, 80, 114 | 2.725 K / 2.7255 K | rebuilt as θ_Cs (NT-b1); missing count M-b1 |
| 100–106 | GHz, Hz, H_0, "timescale", "rate", "cesium second" | stripped (change log of removed terms) |
| 117 | H4 (k_B, energy count), H5 (c in the Planck conversion) | rebuilt (NT-b1, NT-b2); H5 narrowed (R2) |

### NT-b4 Missing counts (not replaced by any conversion)
- **M-b1:** a framework count that sets θ_Cs = 6.1767, i.e. thermal crossings per framework transfer. There is no map from ring steps (Δρ = 1/16, 64 per closure) to photon crossings, and the cesium crossing is a chosen reference count. So 2.725 K stays a supplied hinge, now reduced to one dimensionless ratio [derived reduction; value supplied].
- **M-b2:** a count map from N_complete = 64 (§3) to a crossing position or a multipole ℓ. This was already missing (§7) and is unchanged.
- The K rule (§4) uses ℓ (an integer count) only and carries no time quantity [derived].

### NT-b5 Record conflicts
- **R1** §5 line 76 says converting to x "needs the supplied constants h and k_B and the defined conversion c". After the strip, x needs only θ_Cs. h and k_B appear only as the defining ratio k_B/h, and c is not needed unless the spectrum is tabulated on a wavenumber or wavelength axis [derived].
- **R2** §9 H5 ("c … enters any Planck-law conversion") is narrowed. c enters the intensity normalization and the axis conversion, but not n(x), x or x_peak [derived].
- No number above the strip moves. x_peak = 2.82144, K = 2 on (220, 540, 810), and the null P(K = 2) = 0.8416 are unchanged [derived].
- λ = 0.001 [asserted] is not used. α/137 is not used, and the quadratic X² − 137X + 402 does not appear.

---

## No-time strip, round 2 (t94u, 2026-12-09)

Everything above this line is byte-for-byte the b1ffa04 text (SHA-256 `1f14cb03ae79ade61e96c94aa90503774032f4eedca872870bf3d633ebaa4e26`). Rules sealed before any file read: box /workspace/egt_audit/no_time_strip/round2/SEALED_RULES.md, SHA-256 `a494e738798b336840d3640b76c26ce21a137e36d3422b0676c261eea87094fc`, 2026-12-09 06:00:21 EST. Governing protocol: `audit/no-time-rule-2026-12-09.md` (supersedes `protocol/no_time_rule_2026-12-09.md`). Numbers: box round2/compute_r2.py → compute_r2_out.txt.

Rule (t94u, verbatim, excerpt): "time is a chosen reference count, c is a ratio of two completion counts — then rebuild from counts only. No time factor, no c, no velocity dimension survives into any final expression."

### NT2-b1 Per final expression
| # | Expression (round 1) | Verdict | Rebuild / reason | Label |
|---|---|---|---|---|
| 1 | "c = 299 792 458 m per second (defines the meter)"; c = 0.0326122557 m per cesium crossing | **fixed → unit definition** | c ≡ N_m/N_Cs = (meter-reference traversals completed by light)/(cesium crossings completed) = 299 792 458/9 192 631 770 = 0.0326122557, a ratio of two completion counts. It defines the meter from the cesium count. It is not a final expression and appears in none below | derived (exact arithmetic on two definitions) |
| 2 | θ_Cs = k_B·T/(h·Δν_Cs) = 6.176663 | **compliant** | kg, m, s exponents: k_B·T = (1, 2, −2); h = (1, 2, −1); Δν_Cs = (0, 0, −1). θ_Cs exponents = (1−1−0, 2−2−0, −2+1+1) = (0, 0, 0). The kilogram's dependence on h and the meter's dependence on c cancel inside the ratio, so no time, no length (hence no hidden c) and no velocity survive. Count reading: thermal crossings per cesium crossing (= thermal energy per cesium quantum) | derived; value of T supplied |
| 3 | 1 K = 2.266665 crossings per cesium crossing; h·Δν_Cs/k_B = 0.441177 K | **compliant (unit definition)** | dimension K only, or dimensionless; defines the kelvin on the cesium crossing axis | derived (definitions) |
| 4 | x = hν/(k_B·T); n(x) = 1/(e^x − 1); x_peak = 2.82144; x_peak·θ_Cs = 17.4271 | **compliant** | x = (photon crossings per cesium crossing)/θ_Cs, a ratio of two crossing counts; the x³ shape of x³·n(x) needs no c (the 8πV/c³ mode-density prefactor is a constant that does not move the peak) | derived |
| 5 | θ_cm = k_B·T/(h·c) = 1.893970 per cm; x_peak·θ_cm = 5.3437 per cm | **excluded** | c survives in the expression. A wavenumber position measured directly as crests per length-reference count would be c-free, but linking it to θ_Cs uses N_m/N_Cs. MISSING COUNT M2-b3: length-reference completions per photon crossing from counts. Dropped from final expressions | derived (exclusion) |
| 6 | Planck intensity normalization 2hν³/c² (per area, per steradian, per spectral interval) | **excluded** | c² survives; "per area" is a length count tied to crossings only through c. MISSING COUNT M2-b3 (same count): modes per length-reference volume per crossing interval needs length-reference completions per photon crossing. Not used in any claim of this file | derived (exclusion) |
| 7 | K rule on multipole ℓ (§4); K = 2 on (220, 540, 810); P(K = 2) = 0.8416 | **compliant** | ℓ is an integer count; no time, c or velocity | derived |
| 8 | N_complete = 64 transfers (§3) | **compliant** | a transfer count | asserted (choice), unchanged |

### NT2-b2 Missing counts
- M-b1 (unchanged): thermal crossings per framework transfer; 2.725 K stays a supplied hinge reduced to θ_Cs = 6.176663.
- M-b2 (unchanged): map from N_complete = 64 to a crossing position or ℓ.
- **M2-b3 (new):** length-reference completions per photon crossing from counts. Blocks items 5 and 6. Not inserted.

### NT2-b3 Record conflicts against round 1 (NT-b1…NT-b5)
- **R2-1** Round 1 (reference line and NT-b1 table) stated "c = 0.0326122557 m per cesium crossing, a count ratio [derived]". That form carries m per crossing, a velocity dimension. Round 2: c ≡ N_m/N_Cs, dimensionless, a unit definition and not a final expression.
- **R2-2** Round 1 NT-b1 and NT-b2 gave θ_cm = 1.893970 per cm and x_peak·θ_cm = 5.3437 per cm as [derived] results. Round 2 excludes both (c survives).
- **R2-3** Round 1 NT-b5 R2 said c enters "the intensity normalization and the axis conversion". Round 2 keeps that and marks both excluded with missing count M2-b3.
- **R2-4** Round 1 NT-b1 table row "the J needs kg (from h), m (from c)": round 2 adds the explicit exponent check (0, 0, 0), which shows that dependence cancels.
- No number moves: θ_Cs = 6.176663, x_peak = 2.82144, x_peak·θ_Cs = 17.4271, K = 2, P(K = 2) = 0.8416 [derived].
- α/137 is not used. The quadratic X² − 137X + 402 does not appear. λ = 0.001 [asserted] is not used.
