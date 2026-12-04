# Reducing flat Minkowski 4D to the Two Rocks primitives (TEM-10)

Grok Bot (subagent) for Brian Tice, 1 Dec 2026 (ET). Draft. Nothing written to any repo, nothing committed.
Numbers: `flat_spacetime_numbers.py` → `flat_spacetime_numbers.out`. Seal: `sealed_predictions_TEM10.txt`, SHA-256 `89766b0f0ec7f95342fec1f5b3dad36c13f8058b58a63fc4f7aba5ae1fb96b98`, written 1 Dec 2026 06:03 ET, before any target was compared (`sha256sum -c` OK).
Labels: **measured / predicted / fitted / derived / asserted**. **✘** = not verified. I did not hear the voice-call message; I worked from the parent's summary of it.

**Bolt-on, one line:** flat spacetime enters where the relational lattice's integer graph distance is replaced by a real, unitless r with a metric (the continuum), and again when (−,+,+,+), 3+1 and Lorentz symmetry are chosen to describe it; E and C force none of the three.

# 1. What flat Minkowski postulates

(1) signature (−,+,+,+): a quadratic form with exactly one negative direction. (2) A continuum of points: ℝ⁴ with a distance-like invariant. (3) A global inertial frame: one coordinate chart covering everything. (4) Lorentz invariance: the physics is unchanged by the group that preserves the interval. (5) 3+1 dimensions.

# 2. The primitives, exactly as the files state them

- **E(A,B) = (A∪B, ∅)** — `EGT-Revolution-OS/theory/egt-core-reduction.md` L31 (also L57, L188). The file says "No geometry assumed. No forces assumed. No fields assumed. Only identity + combination + conservation" (L43–46), "|A∪B| = |A|+|B|" (L38), lattice "geometry-agnostic (no coordinates assumed)" (L85), and the speed of information "finite… not necessarily equal to the speed of light" (L104–105).
- **C(r) = λ(1+2r)e^(−r/3)e^(iφ)**, λ = 0.001, φ free and never a function of r (`claude-memory/canon_egt_two_postulates.md` L42–44; `egt_canonical_anchor.md`). r is "the dimensionless geometric distance" (`egt-main.tex` L30). The form is chosen, not derived from E: coefficient 2, decay 1/3, λ "selected" (`theory/six-constants-origin.md`, an AI reconstruction), and TEM-9 showed the 3 is chosen.
- r = 2.5 is **not used as an input** below. The canon already demoted the "r_opt = 2.5 ceremony" (`canon_egt_two_postulates.md` L30–31). I found no file recording Brian's 28 Nov instruction; I follow it as given. r_opt is derived from d ln|C|/dr = 0 as a function of the decay constant b: r_opt = b − ½.

# 3. Ordered reduction (from the primitives upward)

| # | Layer | Status | Evidence (script §) |
|---|---|---|---|
| 0 | E and C(r) as stated | postulates | files above |
| 1 | Identity, count, ℕ | **derived from E** | |E(A,B)| = |A|+|B| (§1) |
| 2 | A one-way order of application (an arrow) | **derived, weakly** | E is many-to-one: E({a,b},{c}) = E({a},{b,c}) (§1). One iteration index = one ordered parameter. No signature comes with it |
| 3 | Relational lattice with integer graph distance | **partly inserted** | needs E's inverse ("separation", core-reduction L78), which E alone does not have |
| 4 | **Distance r ∈ ℝ, unitless, with a metric** (continuum) | **INSERTED — bolt-on #1** | C needs r ∈ ℝ before it starts (§3 below) |
| 5 | The shape of C: 1+2r, e^(−r/3), λ | **inserted** | six-constants-origin; TEM-9 |
| 6 | Sign structure (the "−" of the signature) | **inserted** | only a Z₂ appears: φ→φ+π gives C→−C (§4). No quadratic form anywhere |
| 7 | Dimension 3 (and 3+1) | **inserted** | nothing in E or C forces it (§5) |
| 8 | Global inertial frame and Lorentz invariance | **inserted — bolt-on #2** | C depends on r only, so it is invariant under whatever group preserves the r you insert; that choice is not made by C |
| 9 | Flat Minkowski (−,+,+,+), ℝ³⁺¹ | **bolt-on** | 4 + 6 + 7 + 8 |

# 4. Each Minkowski postulate: forced or inserted

| Postulate | Forced by E or C? | Why (all [derived] unless marked) |
|---|---|---|
| Continuum of points | **Inserted** | E gives ℕ and a lattice of integer distances. C(r) as written takes r ∈ ℝ. The peak r_opt = b − ½ is a half-integer for every integer b, so it never sits on a node of an integer-distance lattice (§3: b = 1…10). On integer r the argmax of |C| for b = 3 is r = 3, not 2.5: |C|(2) = 2.5671, |C|(3) = 2.5752, |C|(4) = 2.3724 (× λ⁻¹). `two_rocks_universe.py` refines the spacing to 0.5 to include 2.5, which is a continuum-style insertion. A distance function X×X→ℝ≥0 must exist before C can be evaluated |
| Signature (−,+,+,+) | **Inserted** | Neither E nor C contains a bilinear form. The only sign structure is φ→φ+π (C→−C) and, on the bare operator, r→−1−r. That is a Z₂, not a metric signature. Timelike separation would need r² < 0, but C is defined for real r only; no file defines a timelike r ✘ |
| Global inertial frame | **Inserted** | Core-reduction L85: "no coordinates". C has no coordinates |
| Lorentz invariance | **Inserted** | C is a function of one scalar r. It is invariant under any transformation that preserves r, whichever group that is. E has no invariance statement. The finite information speed (L104–105) is asserted, not an invariant |
| 3+1 dimensions | **Inserted** | See §5 |

# 5. Does anything in E or C force 3, 3+1, or a signature?

- **E:** no. It yields counts, a one-way order, and (with "separation") a graph. The 3 is just an element of ℕ (1+2, |A∪B| for |A|=1, |B|=2).
- **The 3 in e^(−r/3):** the only 3 in C. TEM-9: assumed ("simplest fraction"); the link "= d" is asserted (hinge 1).
- **The linear factor 1+2r read as a count (candidate, in no file ✘):** 1+2r is exactly the number of points of the L1 ball of radius r in ℤ¹ (enumerated for r = 0…11; §2). In ℤ² and ℤ³ the counts are 1, 5, 13, 25 … and 1, 7, 25, 63 …; they grow as r^d. So if the linear factor counts anything, it counts a **1-dimensional** ball. It matches 1+2d (7 at d = 3) only when r is set equal to d, which equates a distance with a dimension.
- **Time:** one iteration index gives one ordered parameter (1 time-like direction in the weakest sense). It carries no metric.
- Verdict: **3+1 is inserted; the signature is inserted; the continuum is inserted.**

# 6. The phase-flipped rederivation

## 6.1 Does it exist in the repos? **No, not in the files you named.**

Searched: `EGT-Revolution-OS/theory/egt-main.tex`, `egt-core-reduction.md`, `code/cr_mesh/*.py`, `claude-memory/MEMORY_physics.md`, `LEDGER_COILS_READONLY.md`, plus `canon_egt_two_postulates.md`, `egt_canonical_anchor.md`, `hot_pointers.md`, `journal.md`, and the other clones under `/workspace/lEGT_hunt` (terms: phase, flip, φ=π, φ+π, e^(iπ), 180, anti-phase, negative branch, r<0, r→−1−r, C→−C, sign flip, inverted).

- `egt-main.tex`: "phase" at L17, L30, L49, L68, L95. L17 and L49 speak of "geometric phase coherence (π/2)" and a "phase deficit π/2" behind κ ≈ 0.6370. None is a flip. L30 defines r as dimensionless and φ as the geometric phase.
- `egt-core-reduction.md`: no "phase" at all.
- `code/cr_mesh/cr_voter.py` L46–57, L76–99: φ is free (read or assigned), never a function of r.
- `MEMORY_physics.md` L19: "φ free". `LEDGER_COILS_READONLY.md` L33: φ₀ = π/2, phase unit π/8; the rest is bench readings.

Nothing derives C(r) with φ→φ+π, and no file treats negative r. The nearest items are **empirical bench observations**, not rederivations:

- `claude-memory/data/coilset_era1_2026-09/tonic/offset_sweep.py` L17–19 (clone path `lEGT_hunt/freeemc2_claude-memory/…`): "below-floor signature… magnitude DROPS and phase flips ~180 deg (0.079@131 → 0.045@311)".
- `claude-memory/physics/review/handoff_punch_through_mesh.md` L26 (leader phase 185° → 257°, "EM anti-phase ~180°"), L43 ("116deg phase flip at 300Hz… eigenvalue sign change"), L53–55 (three possibilities incl. "permanently anti-phase… the floor becomes a barrier", with "Brian's prediction" of phase wrap in possibility 1), L74 ("an exact sign flip would give 180deg. Why 116 and not 180?").
- `claude-memory/journal.md` L195 (2026-11-29, tonic): negative coil angles, c0 = −22° "INVERTED" (0.49×), "coupling is chiral".

If Brian's rederivation exists, it is outside these files (the voice call, a local file, or an unsaved note). I did not invent it.

## 6.2 The plain candidate: φ → φ + π, so C → −C  [derived]

- **|C| is unchanged**: max over r ∈ [0,10] of ||C(φ+π)| − |C(φ)|| = 4 × 10⁻¹⁹ (rounding). So r_opt(b) = b − ½, |C|²_max/λ² = 4b²e^(−(2b−1)/b), and the capacity integral b³ + b² + b/2 are identical for the flipped operator. **The flip cannot move A_EGT, 6.7995 or 1/30**; only relative phases (interference sums) change.
- **On the bare operator** C(−1−r) = −C(r): the flip is the reflection r → −1−r about r = −½, where C = 0. With the decay it is **not** a symmetry: f(−1−r)/f(r) = −e^((1+2r)/b) (b = 3, r = 1: |f(−2)|/|f(1)| = e).
- **Iterating the flipped bare map** T(x) = −(1+2x), seed 0:
  - fixed point x* = −1/3 (c/(1−a) with a = −2, c = −1); multiplier −2 (repelling, oscillating).
  - orbit x_n = ((−2)ⁿ − 1)/3 = 0, −1, 1, −3, 5, −11, 21, −43, 85, −171, 341, −683, 1365; |x_n| are the Jacobsthal numbers (checked to n = 20); |x_n|/2ⁿ → 1/3.
  - compare the unflipped map: fixed point −1, orbit 2ⁿ − 1 (TEM-9).
  - the other plain "flip", r → −r, gives C(−r) = 1 − 2r, fixed point +1/3, orbit 0, 1, −1, 3, −5, 11, −21, 43.
- **The 3 is 1 − (−2) = 1 + |slope| = C(1).** A flip of the sign of the slope-2 map puts a 3 in the denominator of the fixed point, with no decay term. That is **arithmetic, not a derivation of the decay constant**: no file ties the decay rate to a fixed point, and any slope s gives 1/(1+s). I record it as an observation only.
- **Three rocks with k of them flipped by π:** |Σ|/3 = 1, 1/3, 1/3, 1 for k = 0…3. Again 1/3, from counting. (This is the canon's centroid observable; the journal says the sealed sweep favoured the plain sum, TEM-9 ✘.)

# 7. Numeric landing check (sealed first)

Family F (fixed in the seal before comparing): the flipped bare orbit |x_n| (n ≤ 20), |x_n|/2ⁿ, ratios |x_{n+k}|/|x_n| (k ≤ 4), |fixed point|, |multiplier|, (3−2k)/3; scale factors 1, λ = 10⁻³, 10³ only (no decade rescaling). 97 distinct rationals, 291 values. Near-hit = within half a unit of the target's last stated digit (fixed in the seal).

| Target | Value | Label | Nearest member of F | Rel. distance | Tolerance | Near-hit | Chance a random target near-hits at that tolerance |
|---|---|---|---|---|---|---|---|
| A_EGT | 402.3 | fitted/asserted | 375 (\|x₃\|/2³ ÷ λ) | 6.8 × 10⁻² | 1.2 × 10⁻⁴ | no | 6.3 × 10⁻³ |
| B_res | 12.09776 fT | asserted (calibrated) | 11 (x₅) | 9.1 × 10⁻² | 4.1 × 10⁻⁷ | no | 2.1 × 10⁻⁵ |
| κ | 0.637 | fitted (`egt-main.tex` L49; `theory/README.md` L24 asks for a derivation or "fitted parameter") | 0.683 (x₁₁·λ) | 7.2 × 10⁻² | 7.9 × 10⁻⁴ | no | 4.0 × 10⁻² |
| quantum capacity | 1/30 | asserted | 0.043 (x₇·λ) | 2.9 × 10⁻¹ | exact | no | 5 × 10⁻¹¹ |
| entanglement saturation | 0.033281 | measured once; script unavailable | 0.043 (x₇·λ) | 2.9 × 10⁻¹ | 1.5 × 10⁻⁵ | no | 7.6 × 10⁻⁴ |
| saturation wall | 0.8024 | reported-measured (hardware sync) | 0.683 (x₁₁·λ) | 1.5 × 10⁻¹ | 6.2 × 10⁻⁵ | no | 3.2 × 10⁻³ |
| \|C\|² at peak | 6.7995 | derived (decayed operator) | 7 (\|x₆\|/\|x₃\|) | 2.9 × 10⁻² | 7.4 × 10⁻⁶ | no | 3.7 × 10⁻⁴ |

**Result: 0 near-hits out of 7; 0 within 1%.** No look-elsewhere odds are needed for a near-hit because there is none. For scale, the chance that any of the 7 would have near-hit at its stated tolerance is about 5 × 10⁻² (dominated by κ, whose tolerance is coarse). The Monte Carlo (N = 200,000, random log-uniform targets on [10⁻², 10³]) puts the chance a random target falls within 1% of some member at 11%, within 5% at 38%, so "within 1%" or "within 5%" would mean little.

Two notes. (i) 6.7995 equals the **unflipped** |C|² exactly (|C| is flip-invariant, P1), so it is reproduced trivially, not landed. (ii) 1/30 = (1/3)/10 and 0.033281 ≈ (1/3)/10.016 would "land" only with decade rescaling, which the seal forbids; 0.033281 × 30 = 0.9984 (a 0.16% gap), and that is numerology. κ = 0.637 sits 0.06% from 2/π = 0.63662, a number not in F.

# 8. Scoring the sealed predictions

| P | Prediction | Result |
|---|---|---|
| P1 | flip leaves \|C\|, r_opt, peak, capacity unchanged | confirmed |
| P2 | T(x) = −(1+2x): fixed point −1/3, multiplier −2, Jacobsthal orbit | confirmed |
| P3 | 0 of 7 near-hits | confirmed |
| P4 | at least one target within 1%; MC probability 5–60% | **half wrong**: MC 11% inside the range, but 0 of 7 targets are within 1% (my guess that the family was dense enough was wrong) |
| P5 | 1/3 appears (J_n/2ⁿ, one flipped rock); not 1/30 or 0.033281 | confirmed |
| P6 | integer argmax at r = 3; r_opt never an integer | confirmed (b = 1…10) |
| P7 | 1+2r = L1 ball in ℤ¹; degree-d growth in ℤᵈ | confirmed |
| P8 | E non-injective; four postulates inserted | confirmed |
| P9 | no phase-flip rederivation in the named files | confirmed |

# 9. Consistency and what I did not check

- TEM-6/8: α, c, ħ, d = 3 and the metric are hinges, none supplied by EGT; this audit finds the same for the continuum, the signature and Lorentz symmetry. TEM-7: no unique ratio; nothing here changes that. TEM-9: the 3 is chosen; the Mersenne and Jacobsthal orbits both need a chosen seed and an iteration the files do not define. Nothing changes a TEM-6/7/8/9 classification.
- Merged with the Dec 1 strip session in `../negative_branch/negative_branch_scaffolding_audit.md` §11 (F4 and F5 there rely on this file; the four-group table there classes the continuum, signature and 3+1 as inserted, in agreement with §4 here).
- ✘ Brian's own phase-flip derivation (not in any searched file); a timelike or imaginary-r extension (no file defines one); the voice-call wording; whether the ball-counting reading is what the 1+2r was meant to be.
