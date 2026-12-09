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
