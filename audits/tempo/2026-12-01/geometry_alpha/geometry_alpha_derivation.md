---
title: "Can Euclidean Geometry Alone Produce a Clean Number for α? A Build-Up, the Integer-137 Constructions, and Where It Stops"
subtitle: "TEM-7, revised scope. DRAFT v0.2 for review"
author: "Prepared for Brian Tice Sr. (executor draft, Grok Bot)"
date: "30 November 2026"
---

**Scope.** Ordinary mathematics only. No EGT operators, no Two Rocks, no C(r), no Maxwell postulates. Following Brian's steering (08:42 ET) the Wyler formula, sphere/ball volume ratios, bounded symmetric domains and any measured value of α are **dropped as targets**. The question is: starting from Euclid, is there a closed dimensionless expression that the geometry *forces* (unique, not chosen) and that could be called α? If yes it would be labelled *derived*; otherwise every construction is listed as *attempted* with the place where it fails or brings in a free choice. No repo file was modified and nothing was committed.

**Label legend.** *derived* (exact mathematics or exact arithmetic, script named), *attempted* (a construction that needs a chosen parameter, a chosen target or a chosen convention), *fitted* (a parameter was tuned to a target), *predicted* (stated before computing, see seals), *assumed* (an input I chose), *measured* / *datasheet* (used once, in §8, as context only).

**Seals.** Two files, both written before the computations they cover. `sealed_predictions_TEM7.txt` (SHA-256 `07a293a59e7bc1b25cf65e06f3ec7bb5c91e9d801cc74f76c8e287e8de513e6d`, 30 Nov 2026 08:42:11 ET) was written under the original scope; its target-matching predictions are moot and are not scored. `sealed_predictions_TEM7b.txt` (SHA-256 `7e0cdc268850106901588f2ddfa27175cb55b294ec411dd457594878a62e54b9`, 08:44:12 ET) was written after the scope change and before the integer-137 enumeration and the forced-constant table. §9 scores it.

**Headline.** *Nothing is derived.* Geometry forces many pure numbers (π, φ, √2, √3, 4π sr, packing densities …); all are of order 1 to 13, and none is 137 or 1/137. Every route to 137 needs a chosen integer, a chosen unit or a chosen target. The only non-fitted route would be a uniqueness argument, and none exists (§7).

All numbers below are recomputed by `run_all.sh` (`geometry_numbers.py` for §§2–4, `geo_int_count.py` for §5).

# 1. The question in one line

Is there a unique finite closed form, built only from Euclidean primitives with no free parameters, whose value is the integer part of 1/α, or α itself? "Unique" means: the geometry itself picks it, as the hexagon picks 6 in the plane or the golden ratio picks the regular pentagon. A match found by searching is not forcing (§5, §7).

# 2. Build-up from Euclid (each step *derived*)

**2.1 Primitives.** Point, line, circle; congruence; the parallel postulate. Lengths are only meaningful as ratios, so every candidate for α is a ratio of two lengths, areas, volumes or angles, hence dimensionless.

**2.2 π.** π = circumference ÷ diameter. Lindemann (1882): π is transcendental, so no finite algebraic expression or ruler-and-compass construction equals it. "Finite remainder" therefore means (a) a closed form that names π, or (b) a finite Archimedean stage with a strictly positive remainder. Starting from the hexagon (s = 1, t = 1/√3) and doubling by s₂ₙ = √(2 − √(4 − sₙ²)), t₂ₙ = tₙ/(1 + √(1 + tₙ²)):

| n | lower n·sin(π/n) | upper n·tan(π/n) | π − lower | upper − π |
|---|---|---|---|---|
| 12 | 3.10582854123025 | 3.21539030917347 | 3.576e-2 | 7.380e-2 |
| 96 | 3.14103195089051 | 3.14271459964537 | 5.607e-4 | 1.122e-3 |
| 1536 | 3.14159046322805 | 3.14159703432153 | 2.190e-6 | 4.381e-6 |
| 6144 | 3.14159251669216 | 3.14159292738510 | 1.369e-7 | 2.738e-7 |

Every finite stage leaves a strictly positive remainder (≈ π³/(6n²) below, π³/(3n²) above). π = 3.14159265358979323846…

**2.3 Square, circle, triangle, pentagon.** √2 = diagonal of the unit square; √3 = space diagonal of the unit cube = 2 × height of the unit equilateral triangle; √5 = diagonal of the 1×2 rectangle; φ = (1 + √5)/2 = pentagon diagonal ÷ side = 1.6180339887498949; cos 72° = (√5 − 1)/4 = 1/(2φ) = 0.30901699437494742. Verified to 10⁻⁴¹.

**2.4 Angles.** Triangle angle sum = 180° = π rad (Euclid I.32; this needs the parallel postulate: on a sphere it is 180° + area/R²). 30-60-90 has sides 1 : √3 : 2. The golden triangle (72°, 72°, 36°) has leg/base = φ.

**2.5 Regular polygons.** Interior angle (n − 2)·180°/n. Gauss–Wantzel: the regular n-gon is ruler-and-compass constructible iff Euler's φ(n) is a power of 2. 137 is prime, φ(137) = 136 = 2³·17, so **the regular 137-gon is not constructible**. Its interior angle is 177.3722628°.

**2.6 Platonic solids.** Euler: V − E + F = 2 for all five. Descartes' angular defect: V·(2π − q·face angle) = 4π **exactly** for each:

| solid | V, E, F | dihedral | vertex solid angle | V × defect |
|---|---|---|---|---|
| tetrahedron | 4, 6, 4 | 70.5287794° | 0.551285598 sr | 4π |
| cube | 8, 12, 6 | 90° | 1.57079633 sr | 4π |
| octahedron | 6, 12, 8 | 109.471221° | 1.35934764 sr | 4π |
| dodecahedron | 20, 30, 12 | 116.565051° | 2.96173915 sr | 4π |
| icosahedron | 12, 30, 20 | 138.189685° | 2.63454703 sr | 4π |

**2.7 Solid angle.** Sphere area ÷ r² = 4π = 12.566370614359173 sr; cone of half-angle t subtends 2π(1 − cos t).

# 3. What the geometry forces (unique, no choice inside) — *derived*

| constant | value | what fixes it |
|---|---|---|
| π | 3.14159265358979 | circumference/diameter |
| π/4 | 0.785398163397448 | circle area / circumscribed square |
| π/6 | 0.523598775598299 | sphere volume / circumscribed cube |
| π/(2√3) | 0.906899682117109 | densest circle packing in the plane (Thue 1890, Fejes Tóth 1940; cited) |
| π/√18 | 0.740480489693061 | densest sphere packing in 3-space (Kepler; Hales 2005; cited) |
| √2 | 1.41421356237310 | square diagonal/side |
| √3 | 1.73205080756888 | cube space diagonal/edge |
| φ | 1.61803398874989 | pentagon diagonal/side |
| 4π sr | 12.5663706143592 | solid angle of the full sphere |
| 2π/φ² rad | 2.39996322972865 | golden angle (circle split in the golden ratio) |
| kissing numbers 6, 12, 24 | integers | plane; 3-space (Schütte–van der Waerden 1953); 4-space (Musin 2008) (cited) |

All are O(1) to O(10). None is 137, 1/137, or a simple fraction of them. These are the only things geometry *forces*; which of them (if any) would be called "α" is a naming decision, not geometry.

# 4. Constructions that give exactly the integer 137, with the finite remainder (`geometry_numbers.py` §1.7–1.8)

Remainder = value − 137. "exact" means the remainder is exactly 0. Everything here is *attempted*: the value is real arithmetic, but the construction contains a chosen integer, unit or target.

| # | construction | value | remainder over 137 | where it fails or what is chosen |
|---|---|---|---|---|
| 1 | 11² + 4² (Pythagorean / lattice sum) | 137 | exact 0 | r₂(137) = 8 lattice points (±11, ±4), (±4, ±11). Fermat: *every* prime ≡ 1 mod 4 is a unique sum of two squares (21 such primes below 200). Not special to 137; 137 was the target before the squares were found |
| 2 | 33rd prime | 137 | exact 0 | π(137) = 33; every prime is the n-th prime for some n. The index 33 is read off from 137 |
| 3 | 2⁷ + 2³ + 2⁰ (binary 10001001) | 137 | exact 0 | any integer is a sum of powers of 2. Hamming weight 3 is shared by 22 of the 101 integers in 100–200 |
| 4 | Eddington: T₁₆ + 1 = 16·17/2 + 1 | 137 | exact 0 | 16 is chosen (a counting argument, not Euclid); the "+1" is an add-on |
| 5 | 128 + 3² = 2⁷ + 9 | 137 | exact 0 | the shortest (3-leaf) tree in §5; integers chosen |
| 6 | 4π³ + π² + π | 137.036303775878 | +0.036303775878 (irrational) | three integer coefficients and three exponents chosen; no geometric object has this volume-plus-area-plus-length sum (the units differ) |
| 7 | golden angle 360°/φ² = 360°(2 − φ) | 137.507764050038° | +0.507764050038° (0.3706 % of 137) | the angle itself is forced, but the number 137.5 exists only because the full turn is written as 360 (a unit convention). In radians the same angle is 2.39996…; the closeness to 137 is a unit artifact |
| 8 | Gilson: 29·cos(π/137)·tan(π/(137·29))/π, inverted | 137.035999786699 | +0.035999786699 | contains 137 and 29 as inputs, i.e. presupposes the integer; its author chose 29 to reproduce a laboratory value of the time (Gilson, web page "Fine Structure Constant, alpha"): fitted by construction |
| 9 | 44π | 138.230076757951 | +1.230076757951 | integer 44 chosen; shown to illustrate that near-misses at the ±1 level are generic |
| 10 | subset sums of the Platonic V, E, F values (15 numbers) | 137 unreachable | n/a | all fifteen values (4, 6, 8, 12, 20, 30) are even, so every subset sum is even and the odd integer 137 cannot be formed (derived); 45 of 101 integers in 100–200 are reachable |
| 11 | regular 137-gon | not constructible | n/a | φ(137) = 136 is not a power of 2 (§2.5) |

Note on #6 and #7: the first is a three-parameter fit-shaped expression; the second is the only entry with a geometrical origin, and that origin is the unit degree. Neither is *forced* to be near 137.

# 5. How many simple constructions land on integer 137 by chance (`geo_int_count.py`)

Grammar: leaves {π, √2, √3, φ, 1, 2, …, 9} (13 leaves), operations {+, −, ×, ÷, ^}, complexity L = number of leaves, ordered expression trees (a + b and b + a counted separately). Intermediate values restricted to 10⁻⁶ < |v| < 10⁶, exponents |b| ≤ 30. "Exact" = within 10⁻¹¹ relative of the integer; false positives from near-equal inexact values are estimated at ≈ 0.03 trees even at L = 6 (derived estimate). Counts at L ≥ 5 use meet-in-the-middle interval lookups; a self-check against direct table lookup at L = 3, 4 over every integer 100–200 gives 0 mismatches. (A first run had a sign/reciprocal key collision in the de-duplication; the self-check caught it and all numbers below are from the corrected code.)

| leaves L | raw ordered trees | trees evaluating exactly to 137 | share of raw trees | integers 100–200 reachable | median over 100–200 | rank of 137 (1 = most reachable of 101) |
|---|---|---|---|---|---|---|
| 2 | 845 | 0 | 0 | 2 | 0 | tied low |
| 3 | 109,850 | 2 (only 2⁷ + 9, both orders) | 1.8e-5 | 43 | 0 | 38 |
| 4 | 17,850,625 | 436 | 2.4e-5 | 101 | 436 | 51 |
| 5 | 3,248,813,750 | 56,218 | 1.7e-5 | 101 | 63,482 | 58 |
| 6 | 633,518,681,250 | 7,018,192 | 1.1e-5 | 101 | 8,328,868 | 62 |

Cumulative over L = 2…6: 7,074,848 ordered trees evaluate exactly to 137 (redundant: most differ only by trivial rewrites such as adding and subtracting the same leaf).

Reading: **chance alone lands on integer 137 for 2 trees at 3 leaves, 436 at 4 leaves, 56,218 at 5 leaves and 7.0 million at 6 leaves.** Every integer in 100–200 is reached by L = 4. 137 is *below* the median reachability from L = 5 on, because it is prime (primes in 100–200 have median count 31,538 versus 76,402 for composites at L = 5; 137 ranks 6th of 21 primes). So hitting 137 is neither rare nor special; hitting 128 or 144 is easier. Nearest non-exact values at ≤ 3 leaves, with remainders over 137: (π − √2)⁹ (−0.0731), (√3)⁹ − π (+0.1545), (√3)⁹ − 3 (+0.2961), π⁶/7 (+0.3413), 8^π/5 (+0.4583), 2^(4^√2) (+0.4719), √2·π⁴ (+0.7573).

Subset-sum variant: 0 subsets of the Platonic (V, E, F) values sum to 137 (parity, §4 #10).

# 6. Every construction tried, and where it fails — *attempted*

| construction | what it produces | where it fails or what is chosen |
|---|---|---|
| π = C/d | 3.14159 (derived) | order 1; no scale to make it 1/137 or 137 |
| Archimedean n-gon stage | π with remainder > 0 | n is a free parameter; remainder variable unless n is named |
| regular n-gon with n = 137 | angle 177.3722628°; not constructible | n = 137 is the target, not an output |
| Platonic solids | V − E + F = 2; defect 4π; (V, E, F) values | forced but all small and all even; 137 unreachable by subset sums |
| solid angle 4π sr / full angle 2π | ratio 2 | order 1 |
| packing densities π/(2√3), π/√18 | 0.9069, 0.7405 | forced, order 1; reciprocals 1.103, 1.350 are not 137 |
| golden angle 360°/φ² | 137.5078° | unit convention (360); remainder 0.5078° |
| 4π³ + π² + π | 137.0363038 | chosen coefficients and exponents; dimensionally mixed |
| Eddington 136 + 1 | 137 | counting argument with chosen 16 and an add-on |
| Gilson cos/tan formula | 137.0359997867 | two chosen integers (137, 29); 29 fitted |
| 11² + 4², 33rd prime, binary | 137 exact | the target 137 is the input; any integer has such decompositions |
| exhaustive tree search (§5) | 137 exact, millions of ways | any value reachable at some L; no selection criterion |

None of these is *derived* as α. The rows marked "forced" are derived constants, but they are not α-like.

# 7. The core logical issue

1. **No target, no selection.** Without an external number to match, nothing in Euclidean geometry says which ratio is "α". Geometry supplies a countable set of finite expressions whose values become dense very quickly (at 10⁻¹¹ relative tolerance near 137 there are millions of exact hits; I do not prove density in general), so a hit at some tolerance is easy to get (§5: every integer 100–200 is hit exactly by L = 4).
2. **Choosing a construction needs a criterion.** The criterion is either a target (then the result is *fitted*, and the look-elsewhere count in §5 says how cheap that is) or an aesthetic (then it is a choice, not a derivation).
3. **The only non-fitted route is forcing.** A claim "α = X" would count as derived only if X is the *unique* value that the geometry assigns to a stated, parameter-free question (like π/(2√3) for planar packing). §3 lists everything of that kind I know; none is of order 137 or 1/137. A forcing argument could in principle exist for some construction not in my list, but it would have to say what physical question is being posed (which is outside Euclid) and would have to produce 137-sized numbers without inserting integers.
4. **Integers are not free in geometry.** Integers that geometry does force (6, 12, 24 kissing numbers; 5 Platonic solids; V, E, F of 4–30) never combine into 137 by any forced rule I could find; 137 appears only when an integer such as 137, 29, 16 or 33 is *put in*.

# 8. Where geometry stops, and one line of context

Geometry stops at the forced O(1) constants of §3 and at integers inserted by hand. It does not reach a number near 137 without a chosen parameter. Context only, mentioned once and not used as a criterion: the laboratory 1/α is a measured number (CODATA 2022 137.035999177(21)); caesium and rubidium recoil results differ from each other by about 5σ, and α runs with energy (≈ 1/128 at the Z mass), so even "the" target depends on a measurement and a scale.

# 9. Scoring the sealed predictions (TEM-7b)

| id | prediction (sealed 08:44:12 ET) | outcome | verdict |
|---|---|---|---|
| Q1 | ≥ 100 ordered trees reach exactly 137 at 5 leaves | 56,218 | confirmed |
| Q2 | 137's 5-leaf count below the median of integers 100–200 and not in the top 10% | 56,218 < median 63,482; rank 58 of 101 (at L = 4 it equals the median, 436) | confirmed |
| Q3 | remainders: 4π³ + π² + π − 137 = +0.0363038; 360/φ² − 137 = +0.5077640°; 11² + 4² = 137 with r₂ = 8; 33rd prime; 2⁷ + 2³ + 2⁰ | +0.036303776; +0.507764050°; r₂ = 8; π(137) = 33; binary 10001001 | confirmed |
| Q4 | forced constants all O(1), none 137, 1/137 or simple fraction | largest non-integer is 4π = 12.57 (largest integer: kissing number 24) | confirmed |
| Q5 | nothing labelled *derived* for α; all routes *attempted*; no forcing argument exists | as §4, §6, §7 | confirmed (a negative claim: absence of a forcing argument in my search, not a proof that none exists) |

# 10. Verdict

**Fitted-or-chosen, not derived.** From Euclid alone the geometry forces many clean dimensionless numbers, but none is α-like, and every construction that lands on the integer 137 (or near it with a small finite remainder) contains a chosen integer, a unit convention or a target. There are millions of such constructions at ≤ 6 leaves, so landing on 137 carries no information. The route that would count as non-fitted, a uniqueness proof, is absent. This is a null for the claim "Euclidean geometry derives α"; it is not a proof that no such derivation can exist.

# Appendix: files

`geometry_numbers.py` / `.out` (§§2–4), `geo_int_count.py` / `.out` (§5), `run_all.sh`, `sealed_predictions_TEM7.txt` / `.sha256`, `sealed_predictions_TEM7b.txt` / `.sha256`. The folder `/workspace/egt_audit/geometry_alpha/` holds everything. Pending (not claimed): independent peer check of the cited packing and kissing-number results.
