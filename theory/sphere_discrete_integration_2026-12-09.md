# Discrete integration: the sphere as an accumulation of frames — Two Rocks (2026-12-09)

Labels: **[derived]** follows by stated math from stated inputs (checks in `sphere_check.out`, key numbers reproduced below); **[supplied]** given input; **[asserted]** stated without derivation, or inserted; "labeled only" = an arithmetic coincidence recorded with no interpretation.
Counting convention: a frame is one count; k is a count index. No clock, no rate, no c.
Repo base: freeemc2/EGT-Revolution-OS `b2987fd`.

## 0. Seal
Sealed before any repository file was read.

| Item | Value |
|---|---|
| File | SEALED_RULES.md (box: /workspace/egt_audit/sphere_integration/) |
| SHA-256 | `8beca2d4e74228043c787e2c488789274a36f22b1532a8e95c94908041718698` |
| Sealed | 2026-12-09 06:11:32 EST |
| Check script | sphere_check.py `a9045ff7bf6e56446a246f3fef1ad31e9c149183f2412f334a377d7d3e4c3dec`; output sphere_check.out `d31c8950f083263d263299dfaa76146221dc63074d88e0611bb6a7694ce88db5` |

Supplied (verbatim) [supplied]:
> "DISCRETE INTEGRATION: The sphere is not assumed — it is the running sum of fixed angular steps (sine/cosine frames accumulated). Each added frame is one count, the sum is the surface. Formalize this as the generative mechanism: the sphere emerges from accumulation, not from postulation. Check for any prior file on snapshot accumulation or frame-summation."

Context [supplied]: Δφ = π/32; 32 steps per half-cycle; 64 per closure; phase φ = πρ/2; Δρ = 1/16. Euclidean area 4πρ² is [asserted] (regate 4c1f9a4). Mersenne occupancy o_n = 2^(n−1), M_n = 2^n − 1. The 402 slice reading (1024 × π/8 = 128π) is not resolved here.

## 1. Prior files
Search of EGT-Revolution-OS (theory/, README.md, predictions/, drafts-unpublished/) at `b2987fd` and claude-memory (`0753184`: physics/, crew/, rules/, top-level canon files) for snapshot accumulation, frame summation, sin/cos frames, 64-gon, polygon, running sum, Riemann sum, discrete integration, 2048, 1024. [measured search result]

**No file states the sphere as a running sum of frames, a frame summation, a snapshot accumulation or a 64-gon. [measured]** claude-memory has no hit (the only "polygon" hits are insurance warning-area data). The hits that bear on it:
- `theory/two_rocks_core_derivation_2026-12-08.md:166` (3.6): "The sphere falls out of arranging counts by magnitude on a closed surface where rotation must return. [supplied] The content is [asserted]. No step in this paper derives a sphere, a closed 2-surface or a return condition from 1.1–2.7."
- `theory/spherical_promotion_2026-12-08.md:51`: "The sphere closes by shape — no count needed. [asserted]"
- `theory/two_rocks_core_derivation_2026-12-08.md:144-163` (3.1–3.5): phase φ = πρ/2, 32 steps per half-cycle, Δρ = 1/16, Δφ = π/32, "A full closure (ρ = 0 to 4) is 64 steps."
- `theory/maxwell_strip_gauss_2026-12-09.md:121`, `theory/maxwell_strip_induction_2026-12-09.md:98`: 64 steps make a full turn (64·π/32 = 2π); winding number 1 at ρ = 4.
- `theory/spherical_promotion_2026-12-08.md:29,34`: "32 × 32 = 1024 pairings … [derived] (arithmetic)"; "1024 × π/8 = 402.12 (128π = 402.1239)".
- `theory/spherical_promotion_2026-12-08.md:36` (also quoted in `theory/cmb_bubble_overlap_2026-12-09.md:46`): two shells of radius 32, depth 1, lens 4π·32·1 = 402.12.
- `theory/spherical_promotion_2026-12-08.md:105`: "4π × 32 × 1 = 402.12 is 4πR·(depth 1). The sphere area at ρ = 32 is 4π·32² ≈ 12,868; 128π equals the area at ρ = √32."
- `theory/two_rocks_core_derivation_2026-12-08.md` §0a R-4 (`:71-77`): Euclidean area 4πρ² [asserted]; occupancy 2^(n−1) is exponential in n, not ∝ ρ².
- `theory/cmb_bubble_overlap_2026-12-09.md:49,116`: N_complete = 1024 (32 × 32 pairings) recorded as an alternative.

## 2. (a) The frame [derived]
F_k = (cos θ_k, sin θ_k), θ_k = kπ/32. k = 0 … 63 gives 64 frames per closure, 32 per half-cycle (check: 2π/(π/32) = 64). F_0 = (1,0), F_16 = (0,1), F_32 = (−1,0), F_48 = (0,−1): the quarter-turn landmarks fall on frame 16 (16 = ρ-step count of one quarter-turn, ρ = 1 at Δρ = 1/16). One frame is one count: a frame is a completed step of the ring [supplied]. A frame is a position on the ring, with no weight.

## 3. (b) The ring: 64-gon, perimeter, area, and where π enters
Unit circumradius. P_N = 2N sin(π/N), A_N = (N/2) sin(2π/N). [derived]

| N | P_N | P_N/2 − π | A_N | A_N − π |
|---|---|---|---|---|
| 4 | 5.6568542495 | −3.132e−1 | 2.0000000000 | −1.142 |
| 8 | 6.1229349178 | −8.013e−2 | 2.8284271247 | −3.132e−1 |
| 16 | 6.2428903045 | −2.015e−2 | 3.0614674589 | −8.013e−2 |
| 32 | 6.2730969811 | −5.044e−3 | 3.1214451523 | −2.015e−2 |
| **64** | **6.2806623139** | **−1.261e−3** | **3.1365484905** | **−5.044e−3** |
| 128 | 6.2825545019 | −3.154e−4 | 3.1403311570 | −1.261e−3 |
| 1024 | 6.2831754506 | −4.928e−6 | 3.1415729404 | −1.971e−5 |

Limits: P_N → 2π = 6.283185307, A_N → π = 3.141592654. Residuals fall by 4 per doubling of N (second order). For the 64-gon: perimeter 6.2806623139 (0.0401% below 2π), area 3.1365484905 (0.161% below π). [derived]

Where π enters [derived]:
- **No finite-N quantity needs π.** The chord of the N-gon follows from the quarter-turn chord √2 by bisection: chord_2N = √(2 − √(4 − chord_N²)). The 64-gon perimeter 6.280662313909 is reproduced by this recurrence with no π (check, N = 4 … 1024). Also sin(π/64) = ½√(2 − √(2+√(2+√(2+√2)))) = 0.0490676743. Every finite-ring length is a nested square root, an algebraic number.
- 64 = 4 quarter-turns × 16 = 4 × 2⁴: four bisections of each quarter-turn. That the supplied ring has 16 steps per quarter-turn is [supplied]. 64 = 2⁶ = M₆ + 1 = o₇ is labeled only.
- **π enters in two places.** (i) The step is written in radians (Δφ = π/32): radian measure is the unit in which a full closure is 2π. In counts the closure is 64 steps and the half-closure is 32 steps, a ratio 2, with no π. So the π in Δφ is an **inserted unit of angle** [asserted]. (ii) The limit N → ∞ of N sin(π/N) is π: the limit of a count sequence that has no finite-N value of π. π is the limit constant, reached only as N → ∞.
- So "π = closure count" holds only as the ratio 64 : 32 (a count ratio, no constant). The number π itself is not a count; it is the radian measure of the closure and the limit of the polygon sequence. [derived]

## 4. (c) A surface needs a second family of frames
- A plane ring gives a curve (the 64-gon boundary and its disc). A surface in three dimensions needs frame pairs (θ_j, φ_k) with the point (sin θ cos φ, sin θ sin φ, cos θ). Here the azimuth φ_k = kπ/32 is the ring of §2, and the polar θ_j = jπ/32 is a second ring in a plane containing the axis. [derived: construction]
- **The second family is not derived from the first ring.** The first ring lies in one plane. The second is a copy of the ring in a plane that contains the axis, which needs a third direction and an embedding. No file derives it; 3.6 (`two_rocks_core_derivation_2026-12-08.md:166`) marks the sphere's content [asserted]. Status: **asserted** (as input). [derived: no step supplies it]
- **Counting rules, labeled only** (arithmetic):
  - polar 32 × azimuth 64 = **2048** cells (the full sphere at the ring step; polar covers π, azimuth covers 2π);
  - polar 32 × azimuth 32 = **1024** (ring pairings, the supplied 32 × 32);
  - polar 16 × azimuth 64 = **1024** (a hemisphere of polar bands at the ring step);
  - ordered pairs of the 64 ring frames 64·63 = 4032; unordered C(64,2) = 2016.
- 1024 emerges as a frame-pair count in two different ways (32×32 and 16×64); the rule that selects one is not supplied. 1024 × π/8 = 402.1239 = 128π = 32 × 4π (labeled only). Mean solid angle per cell: 4π/2048 = 6.1359e−3 sr; 4π/1024 = 1.2272e−2. The 402 slice reading is not resolved here.

## 5. (d) Does the cell sum converge to 4π?
Cell weight sin θ_j Δθ Δφ, polar N cells (Δθ = π/N), azimuth M = 2N cells (Δφ = 2π/M). Target 4π = 12.56637061. [derived, numerics]

| N | M | left/right endpoint | residual | midpoint | residual | band-difference | residual | chord polyhedron | residual |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 0.00000000 | −1.000 | 19.73920880 | +5.708e−1 | 12.56637061 | 0 | 0.00000000 | −1.000 |
| 2 | 4 | 9.86960440 | −2.146e−1 | 13.95772840 | +1.107e−1 | 12.56637061 | 0 | 6.92820323 | −4.487e−1 |
| 4 | 8 | 11.91366640 | −5.194e−2 | 12.89525959 | +2.617e−2 | 12.56637061 | 0 | 11.01343908 | −1.236e−1 |
| 8 | 16 | 12.40446299 | −1.288e−2 | 12.64748079 | +6.455e−3 | 12.56637061 | 0 | 12.16668944 | −3.181e−2 |
| 16 | 32 | 12.52597189 | −3.215e−3 | 12.58657971 | +1.608e−3 | 12.56637061 | 0 | 12.46569409 | −8.012e−3 |
| **32** | **64** | **12.55627580** | **−8.033e−4** | **12.57141863** | **+4.017e−4** | **12.56637061** | **0** | **12.54115364** | **−2.007e−3** |
| 64 | 128 | 12.56384722 | −2.008e−4 | 12.56763235 | +1.004e−4 | 12.56637061 | 0 | 12.56006337 | −5.019e−4 |
| 128 | 256 | 12.56573978 | −5.020e−5 | 12.56668603 | +2.510e−5 | 12.56637061 | 0 | 12.56479362 | −1.255e−4 |
| 256 | 512 | 12.56621291 | −1.255e−5 | 12.56644947 | +6.275e−6 | 12.56637061 | 0 | — | — |
| 1024 | 2048 | 12.56636076 | −7.844e−7 | 12.56637554 | +3.922e−7 | 12.56637061 | 0 | — | — |

Row N = 32, M = 64 is the supplied ring step in both angles (2048 cells).

Closed forms [derived]: with D = π/N, left/right sum = 4π·(D/2)·cot(D/2) = 4π(1 − D²/12 − …); midpoint = 4π·(D/2)/sin(D/2) = 4π(1 + D²/24 + …); N = 32 gives 12.5562758 and 12.5714186. Both are second order (residual ratio N = 16 vs 32: 4.002 and 4.003); the chord polyhedron is also second order (3.992).

- **First N with |residual| < thr (M = 2N):**

| thr | left | midpoint | chord polyhedron |
|---|---|---|---|
| 1e−2 | 10 | 7 | 15 |
| 1e−3 | 29 | 21 | 46 |
| 1e−6 | 907 | 642 | ≈ 1.45e3 (second-order extrapolation; not run) |

- **Result for sin-weighted cells (left, midpoint) and for the chord polyhedron:** the sum equals 4π **only in the limit** N → ∞; no finite N is exact. At the supplied ring step (N = 32, M = 64) the residuals are −8.0e−4 (left), +4.0e−4 (midpoint), −2.0e−3 (chord polyhedron). [derived]
- **Exact at finite count:** the band-difference weight w_j = cos θ_j − cos θ_{j+1}, summed over azimuth cells, telescopes: Σ_j w_j = cos 0 − cos π = 2, so S = 2 × (azimuth sum 2π) = 4π. It is exact at every N tested, including N = 1 (residual < 1e−12). [derived] The azimuth sum M·Δφ = 2π is the closure angle in radians (π enters as in §3).
- The exact rule uses differences of the cos components of consecutive frames (a count-level quantity), not sin θ_j Δθ. That the weight of a polar cell equals the difference of z-coordinates of its bounding frames is the zone-area theorem (a zone has area 2πR × height). That theorem is a Euclidean fact, not a count [asserted: inserted].
- Unit weight per cell (each frame = one count) gives S = 2048 = the number of cells: a count, not an area. Equal-angle cells have unequal weights: for N = 32, M = 64 the pole band weight is 4.727e−4 and the equatorial band 9.623e−3 (ratio 20.36); the mean is 6.136e−3. Equal-area cells need equal steps in cos θ, not in θ. [derived] So a "fixed angular step" sum is not a sum of equal counts weighted equally.

## 6. (e) Is "the sum is the surface" derived?
**Not derived. Asserted**, as a whole. Part by part:

| Piece | Status | Note |
|---|---|---|
| Each frame is one count; the ring has 64 (32 per half) | supplied; the count 64 and the ratio 64 : 32 derived | no weight yet |
| Frame coordinates as exact numbers | derived from bisection | nested √; no π needed for any finite N |
| sin, cos as functions of an angle in radians | **inserted** | radian measure is where π enters (§3); bisection gives the finite frames without it |
| Closure angle 2π | **inserted** as a unit | in counts: 64 steps; 2π = 64 · π/32 uses radian measure |
| Radius R (scale) | **inserted** | all frames are unit; area ∝ R². R = ρ is the identification in R-4 and is [asserted] |
| Second angle family and its counting rule (2048, 1024) | **asserted** | not derived from the first ring (§4) |
| Area measure sin θ dθ dφ / zone-area theorem / Euclidean distance in the polyhedron | **inserted** | this is the Euclidean 4πρ² content of R-4; both the band rule and the polyhedron use it |
| Surface = limit N → ∞ of the sums | derived as a limit | exact at finite N only for the band-difference rule, and that rule is itself the inserted measure |

So the sphere's area is **not generated by the accumulation**. What accumulation gives: a count of cells (2048) and a ring with algebraic frame coordinates. What is added to get 4π: the second family, the radian unit, the radius, and the Euclidean measure. "The sphere emerges from accumulation, not from postulation" is therefore **asserted**: the postulates move into the second family, the unit and the measure.

## 7. Lens cap check (labeled arithmetic) [derived]
- Cap area 2πRh; two caps 4πRh = 4π·32·1 = 402.1239 (R = 32, h = 1). One cap 201.0619.
- Cap half-angle arccos(1 − h/R) = 0.250656 rad = 2.5532 ring steps (non-integer).
- Whole polar steps give cap areas (R²·2π(1 − cos(sπ/32))): 1 step 30.98, 2 steps 123.63, 3 steps 277.05, 4 steps 489.76. Lens (two caps): 61.96, 247.25, 554.09, 979.52. **402.12 falls between 2 and 3 steps (cap 201.06 between 123.63 and 277.05); no whole number of polar steps gives it.**
- 128π is the sphere area at radius √32 (`spherical_promotion_2026-12-08.md:105`); 128π/4π = 32 = the number of steps per half-cycle (labeled only).

## 8. (f) Record conflicts (stated; none reconciled)
- **RC1 4πρ² asserted.** The frame sum does not derive it. The exact rule contains the Euclidean zone measure; the sin-weighted rules need sin θ dθ dφ. 4πρ² stays [asserted] (R-4, `two_rocks_core_derivation_2026-12-08.md:71-77`).
- **RC2 Mersenne occupancy.** o_n = 2^(n−1) counts transfers per shell; it grows ×2 per shell. A frame lattice with a fixed angular step has 2048 cells at every radius (the count does not grow with ρ; the area per cell grows ∝ ρ²). If the step halves each shell, cells grow ×4 per shell (2, 8, 32, 128, 512, 2048 for N = 1 … 32, M = 2N) against ×2 for o_n (1, 2, 4, 8, 16, 32). The two counts differ by a factor 2 per shell. Frames and Mersenne occupancy are different counts, and no map from one to the other is supplied.
- **RC3 "The sphere closes by shape — no count needed." [asserted]** (`spherical_promotion_2026-12-08.md:51`) vs the supplied "the sphere is the running sum … each frame is one count". Both are on record.
- **RC4 3.6 of `two_rocks_core_derivation_2026-12-08.md`:** "The sphere falls out of arranging counts by magnitude on a closed surface where rotation must return [supplied] … [asserted]." This file's mechanism (accumulating frames) is a different route to the same unproven content.
- **RC5 1024.** 1024 emerges as 32 × 32 and as 16 × 64; 2048 is the full-sphere cell count at the ring step. The record carries 1024 as "pairings" (`spherical_promotion_2026-12-08.md:29`). The slice-versus-sphere reading is not resolved here.
- **RC6 lens-cap.** 4π·32·1 = 402.12 is two caps of depth 1 on R = 32, which is 2.553 polar steps and no whole count; `spherical_promotion_2026-12-08.md:105` records that the sphere area at ρ = 32 is 12,868.
- **RC7 phase law.** The ring phase φ = πρ/2 has Δφ = π/32 with the radian unit; the retired flat law πρ/4 is not used.

## 9. Open hinges
- **SH1** The second angle family: no derivation from the two-rock axiom or the first ring.
- **SH2** The radian unit (π) and the closure angle: replaced here by a 64 : 32 count ratio, but every area expression still carries π.
- **SH3** The area weight: what count-level rule gives the solid angle of a cell. The exact weight (cos difference) and the Euclidean embedding are inserted.
- **SH4** Radius: the map from shell index n or ρ to the sphere radius R (R-4).
- **SH5** The cell count versus Mersenne occupancy (RC2): no map.
- **SH6** Which of 2048 or 1024 is the "sphere" count, and what 1024 × π/8 corresponds to (item 4).
- **SH7** Whether 64 = 2⁶ = o₇ is structural or coincidental: labeled only.
- **SH8** A rule that makes equal-count cells equal-area (equal steps in z, not θ) conflicts with "fixed angular steps"; the fixed-angle rule gives a 20:1 spread of cell weights.

## 10. Not used
No time quantity, no c, no velocity dimension. α/137 is not used; the quadratic X² − 137X + 402 = 0 does not appear. λ is not used. No sealed file is edited.

---

## Brian-supplied correction (t95u, 2026-12-09): lens-cap remainder as separation

Everything above this line is byte-for-byte the edabb5d text (SHA-256 `41f57b5db2612ac82d22d2a1168bb888c1ce73e91c795ac881790ba01117b87e`). Rules sealed before any file read: box /workspace/egt_audit/sphere_integration/t95u/SEALED_RULES.md, SHA-256 `90b8faf2a59a71fbb18cc954698c4eb8a5feb0b9efece111b9705d9954b057fb`, 2026-12-09 06:19:18 EST. Numbers: box t95u/t95u_check.py → t95u_check.out (integer-pair check with sympy).

### C-1 Supplied text
Brian-supplied correction (t95u), verbatim [supplied]:
> "The C(r) function was never a fixed function — it is a count. The 0.5 in 2.55 is not a fractional ring step. It is a separation at whatever scale was being measured, expressed as a time artifact. Under the no-time rule, strip that 0.5 as a time-dressed separation and re-evaluate whether the 402.12 lens cap lands on a whole count. Also note: 128π being the area at ρ=√32 rather than ρ=32 is consistent with the separation reading — √32 is the geometric mean of the scale, not a shell index."

### C-2 How 2.5532 was computed (recompute) [derived]
- Setup [supplied, §7]: two caps of depth h = 1 on a sphere of radius R = 32; lens 4πRh = 4π·32·1 = 128π = 402.123860. Ring step Δφ = π/32 rad (32 steps per half-cycle) [supplied].
- cos θ = (R − h)/R = 1 − 1/32 = 31/32 = 0.9687500000.
- θ = arccos(31/32) = 0.2506556623 rad.
- steps = θ/(π/32) = 32θ/π = 2.5531576112 ring steps.
- **The computed value is 2.5532, not 2.55. The remainder above 2 whole steps is 0.5532 (0.553158), not 0.5 (0.55).** The 0.5 in the supplied text is read as the rounded 0.55. [derived: value; supplied: the reading of "0.5"]
- Small-angle check: θ ≈ √(2h/R) = √(1/16) = 1/4 = 0.25 rad → (32/π)·0.25 = 2.546479, close to 2.553158. The exact-vs-approximation gap is +0.006679 steps. [derived]

### C-3 Strip of the separation [derived unless labeled]
- Split: 2.553158 = **2** (whole part, taken as the count [supplied: t95u]) + **0.553158** (remainder, taken as a separation term [supplied: t95u]).
- Postulate behind the remainder: a cap's half-angle compared with a ring step is an angle ratio, θ/(π/32). No clock, no rate per second and no c appear in it. The "time artifact" reading [supplied] has no time-bearing quantity to strip in this expression; the expression is already dimensionless. **No time, c or velocity survives in any expression of this section.** [derived]
- The remainder as a separation can be read on two different axes; both are reported, neither is chosen:
  - angle axis: 0.553158 ring steps = 0.054309 rad;
  - depth axis: depth of the 2-step cap h₂ = 32(1 − cos(2π/32)) = 0.614871; shortfall against h = 1 is 1 − h₂ = **0.385129** depth units.
  [derived]

### C-4 Results per reading
| # | Reading | Computation | Result | Whole count? | Label |
|---|---|---|---|---|---|
| (i) | cap at exactly 2 steps | θ₂ = 2π/32 = π/16 = 0.196350 rad; h₂ = 32(1 − cos(π/16)) = 0.614871; one cap 2πRh₂ = 123.627155; lens 247.254311 | lens/128π = 0.614871 | step count 2 is whole, but the lens is 247.25 ≠ 402.12 (−38.5%) | derived |
| (ii) | cap at 3 steps | θ₃ = 3π/32 = 0.294524 rad; h₃ = 32(1 − cos(3π/32)) = 1.377909; one cap 277.045094; lens 554.090189 | lens/128π = 1.377909 | step count 3 is whole, but the lens is 554.09 ≠ 402.12 (+37.8%) | derived |
| (iii) | depth needed for lens = 128π, integer steps | with R = 32: h = 128π/(4π·32) = **1** exactly (the supplied depth). With a free R and integer k steps: R² = 32/(1 − cos(kπ/32)). k = 1: R = 81.520065, h = 0.392541; k = 2: R = 40.809189, h = 0.784137; k = 3: R = 27.260867, h = 1.173844; k = 4: R = 20.503324, h = 1.560723 | h = 1 is needed; at R = 32 it gives 2.553158 steps | area is 402.12; step count is not whole | derived |
| (iv) | integer pair (R, k): 4πR²(1 − cos(kπ/32)) = 128π | R² = 32/(1 − cos(kπ/32)), k = 1 … 63 mod 64. Degree of R² over Q: 16 (k odd), 8 (k ≡ 2 mod 4), 4 (k ≡ 4 mod 8), 2 (k ≡ 8 mod 16), 1 only at k = 16 and k = 32 | k = 16: R² = 32 (rational), R = √32 ∉ ℤ (the equatorial cap, h = R). **k = 32: R² = 16, R = 4 ∈ ℤ, h = 2R = 8**: the "cap" is the whole sphere, and the two caps are two full spheres, 2 × 4π·4² = 128π. Every other k: R² irrational, R not integer | integer R only in the degenerate whole-sphere case | derived (sympy minimal polynomials) |
| (v) | remainder 0.553158 maps to a supplied separation count | search of this file and the canon theory files for a supplied separation count: none | **MISSING COUNT M-s1:** a separation count whose value is 0.553158 (angle axis) or 0.385129 (depth axis). None supplied; none inserted | not testable | supplied absence [measured search] |

### C-5 √32 as geometric mean
- √32 = √(1·32) = 5.656854. The factor pair is not unique: √(1·32) = √(2·16) = √(4·8) = √32. Choosing 1 and 32 is **asserted** unless a rule selects them. [derived: the products; asserted: the choice]
- 4πρ² at ρ = √32: 4π·32 = **128π = 402.123860** = the lens 4π·32·1. At ρ = 32: 4π·32² = 12867.9635. [derived]
- So: **the area at ρ = √32 equals 128π, which equals the two-cap lens of depth 1 on R = 32.** [derived]
- "√32 is the geometric mean of the scale, not a shell index" is [supplied]. No shell-index role of √32 is derived here.
- Link to (iv): k = 16 (a quarter-turn polar angle) with R = √32 gives h = R and a lens of 2 × 2π·32 = 128π: two hemispheres = one full sphere of radius √32. [derived]

### C-6 "C(r) is a count, not a fixed function" [supplied]: record conflicts only
- This file does not use C(ρ) or C(r) (the only "C(64,2)" is a binomial coefficient, §4). No conflict inside this file. [measured]
- Canon/record: `theory/six-constants-origin.md:47` is headed "Overall functional shape of C(r)" and calls it "the minimal analytic function"; `theory/maxwell_strip_gauss_2026-12-09.md:3,69`, `theory/maxwell_strip_induction_2026-12-09.md:3,97`, `theory/maxwell_strip_lorentz_2026-12-09.md:3` and `theory/horizon_compression_ratio_2026-12-09.md:22` write C(ρ) = λ(1+2ρ)e^(−ρ/3)e^(iπρ/2) as a function of a continuous ρ. **RC-t95-1:** these treat C as a function; the t95u text says C is a count. Recorded, not reconciled.

### C-7 Verdict (t95u)
**The 402.12 lens does not land on a whole ring-step count at the supplied geometry (R = 32, h = 1): 2.553158 steps.** [derived]
- Whole step counts at R = 32 give lens areas 247.25 (2 steps) and 554.09 (3 steps), not 402.12. [derived]
- An integer (R, steps) pair gives 128π only for R = 4, steps = 32, where the cap is the whole sphere (degenerate). [derived]
- Stripping the remainder as a separation does not change the arithmetic: 2 + 0.553158 = 2.553158. It relabels the remainder; it does not remove it from the angle ratio. [derived]
- Whether 0.553158 is a separation remains [asserted]: no separation count is supplied (M-s1).

### C-8 Open hinges (t95u)
- **M-s1** A supplied separation count equal to 0.553158 (angle axis) or 0.385129 (depth axis).
- **M-s2** Which axis carries the separation: angle (ring steps) or depth.
- **M-s3** Which factor pair (1·32, 2·16, 4·8) makes √32 "the geometric mean of the scale".
- **M-s4** A count-level reading of C (t95u "C is a count") reconciled with the function form (RC-t95-1).

---

## Brian-supplied (t96u, 2026-12-09): lens-cap count under the spherical kernel

Everything above this line is byte-for-byte the text after the t95u section, which includes the t95u section. Addendum sealed before computing: box /workspace/egt_audit/sphere_integration/t95u/t96u_ADDENDUM_SEAL.md, SHA-256 `ce24b7cca3db01e133632e8639419461435c74f3d1a1e748045623a565eb5f94`, 2026-12-09 06:19:58 EST. Numbers: box t95u/t96u_check.py → t96u_check.out.

### D-1 Supplied text
Brian-supplied (t96u), verbatim [supplied]:
> "The fractional remainder (0.5532) appeared because the measurement was taken from the flat-frame snapshot. Under the spherical form, the count closes on itself — the 0.5532 is not a missing piece of a count, it is the projection artifact of reading a closed spherical count through a flat snapshot. When the same lens cap (402.12) is evaluated under the spherical kernel with the no-time rule applied, the count should close to a whole number. Test this: recompute the 402.12 lens cap using the spherical C(ρ) with phase rate πρ/2, strip any time-dressed quantities, and check whether the ring-step count lands on an integer. Label as Brian-supplied, derive not assume, append as new commit."

Sealed prediction [supplied]: "the ring-step count lands on an integer". Integer tolerance [sealed]: |n − round(n)| < 1e−6.

### D-2 Reading rules and no-time strip
- Phase φ = πρ/2; ring step Δφ = π/32 ↔ Δρ = 1/16; steps = ρ/Δρ = 16ρ = φ/Δφ. [supplied]
- "Phase rate πρ/2" is phase per unit ρ, not per second. No candidate carries a time, c or velocity dimension. [derived]
- Kernel [supplied]: |C(ρ)| = λ(1+2ρ)e^(−ρ/3). λ cancels in all ratios below (λ asserted per regate 4c1f9a4; not used).

### D-3 Candidates (all sealed before computing; all reported)
| # | Reading | Computation | Steps | \|n − round(n)\| | Integer? | Integer by construction? | Verdict |
|---|---|---|---|---|---|---|---|
| (a) | cap polar angle as phase steps (flat reading) | arccos(31/32)/(π/32) = 0.2506556623/0.0981747704 | **2.553158** | 0.446842 | no | — | **miss** |
| (b) | cap depth h = 1 as a ρ-interval | 1/(1/16); phase π·1/2 = π/2 (quarter turn) | **16** | 0 | yes | yes: h = 1 and Δρ = 1/16 are supplied, and 1/(1/16) = 16 | **tautological** |
| (c) | area 402.12/(4π) = 32 = ρ², ρ = √32 | √32 × 16 = 5.656854 × 16 | **90.509668** | 0.490332 | no | — | **miss** |
| (d) | arc length R·θ on R = 32, read as ρ | 32 × 0.2506556623 = **8.020981**; × 16 | **128.335699** | 0.335699 | no | — | **miss** |
| (e1) | \|C\|-weighted, reference ∫₀¹\|C\|dρ, interval [0, 1] (depth) | ∫₀¹\|C\| / ∫₀¹\|C\| | **1.000000** | 0 | yes | yes: numerator = denominator by the choice of interval | **tautological** |
| (e2) | \|C\|-weighted, interval [0, 2.553158/16] (polar steps as ρ) | 0.179981/1.653655 | 0.108838 | 0.108838 | no | — | **miss** |
| (e3) | \|C\|-weighted, interval [0, 2/16] | — | 0.083227 | 0.083227 | no | — | **miss** |
| (e4) | \|C\|-weighted, interval [0, 3/16] | — | 0.130309 | 0.130309 | no | — | **miss** |
| (e5) | Re C-weighted, [0, 1] | ∫₀¹\|C\|cos(πρ/2)dρ / ∫₀¹\|C\|dρ | 0.577930 | 0.422070 | no | — | **miss** |
| (e6) | cos²φ-weighted, [0, 1] | — | 0.430118 | 0.430118 | no | — | **miss** |
| (e7) | Re C-weighted, [0, 2.553158/16] | — | 0.107639 | 0.107639 | no | — | **miss** |
| (e8) | Re C-weighted, [0, 2] | — | −0.369831 | 0.369831 | no | — | **miss** |

Note on (d): the supplied candidate value was "32·θ = 8.0105 → 128.17 steps". The computed arc length is R·θ = 8.020981, giving 128.335699 steps. The pole-to-rim chord is 2R·sin(θ/2) = **8 exactly** (sin(θ/2) = √((1 − 31/32)/2) = 1/8). 8.0105 is not reproduced by the arc, the chord or the base radius (R·sin θ = 7.937253). [derived]

### D-4 Verdict (t96u)
- Sealed prediction "the ring-step count lands on an integer": **not met by any derived reading.** The two integers found, (b) 16 and (e1) 1, are put in by construction from supplied values. [derived]
- Overall: **0.5532 is not shown to be a projection artifact.** No candidate gives an integer that is derived rather than inserted, and no map from the flat reading (a) to a spherical reading that closes on an integer is derived. "Projection artifact of reading a closed spherical count through a flat snapshot" remains **asserted** [supplied].

### D-5 Record conflicts
- **RC-t96-1** t95u reads the 0.5532 remainder as a separation ("a time-dressed separation"); t96u reads it as a projection artifact of the flat-frame snapshot. Both are supplied; neither is derived. Recorded, not reconciled.
- **RC-t96-2** The supplied candidate (d) value 8.0105 differs from the computed arc length 8.020981 (and from the chord 8).

### D-6 Open hinges
- **M-t96-1** A derived map from the flat polar-angle reading to a spherical-kernel count. Without it, "projection artifact" has no count form.
- **M-t96-2** Which candidate reading is the spherical-kernel reading of the lens cap: none is selected by the supplied text.
