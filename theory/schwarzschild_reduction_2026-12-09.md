# Schwarzschild Reduction to Count Balance — Two Rocks (2026-12-09)

**Status:** Part 1 = record snapshot (verbatim). Part 2 = spherical rebuild from the two-rock core. Supersedes nothing in the repo; the unpushed 2026-12-09 fold-depth draft is not used (fold/recurrence-turn-back framing excluded).

Labels: **[derived]** = follows by stated math from stated inputs, checked numerically (compute_out.txt, reproduced in §2.9); **[supplied]** = given input; **[asserted]** = stated without derivation.

## 0. Seal

Sealed before any repository file was read for this task.

| Item | Value |
|---|---|
| File | SEALED_RULES.md (box: /workspace/egt_audit/schwarzschild_reduction/) |
| SHA-256 | `4e88d186d573421b58a2e321b19b3316e2c4e8c257aa2bf1a9454bfaec8eb9d4` |
| Sealed | 2026-12-09 05:30:54 EST |
| Repo base | freeemc2/EGT-Revolution-OS `252b7b9` |

Sealed decision rule (verbatim): "Horizon from geometry alone" = a finite crossing (ratio = 1) whose location involves no constant beyond the two-rock axiom, the kernel coefficients (2, 1/3, π/2) and the supplied ring structure (32 steps/half-cycle, Δρ = 1/16). λ-dependence must be disclosed; a crossing that moves with λ is not geometry-alone. A crossing that needs a chosen n→ρ map or a chosen constant is "conditional on <named choice>". A crossing only as n→∞ is "no finite crossing". A horizon radius in metres requires a count-to-length reference and cannot come from geometry alone. Factor-2: M_n/o_n → 2 labeled structural coincidence unless a derivation maps it to the 2 in 2GM.

Supplied core reduction (verbatim) [supplied]:
> "Schwarzschild is the ratio of escape energy to total energy. Escape energy is the work to move a transfer from the shell outward to infinity. Total energy is the transfer's own count plus the shell's accumulated count. The horizon is where outgoing transfer count equals self-sourced count at the same shell — count-out equals count-in. GM/c^2 is that balance written in SI. The infinity is an artifact of demanding the comparison at infinite radius; the two-rock version compares at the shell itself. No singularity — the information compresses and stays, it does not fall through."

Kernel: C(ρ) = λ(1+2ρ)e^(−ρ/3)e^(iπρ/2), λ = 0.001. [supplied] λ is [asserted] per regate 4c1f9a4.

---

# Part 1 — Record snapshot (verbatim, unchanged)

No flat-frame (πρ/4) Schwarzschild or r_s derivation exists in this repository. Search at `252b7b9` (theory/, code/, predictions/ including PDF text, lightning-equalization/) for "Schwarzschild", "r_s =", "2GM/c", "event horizon", "horizon radius" returns only the two record lines below; neither computes r_s.

1. `theory/two_rocks_core_derivation_2026-12-08.md:239` (verbatim):
> 6.4 Schwarzschild factor: transfer feeding back into its own count (the Mersenne rule running on itself). [supplied; content asserted] The recurrence M_(n+1) = 2M_n + 1 (2.6) is a self-feeding count. No mapping from this recurrence to the Schwarzschild factor (1 − 2GM/(rc²)) is shown here. [asserted]

2. `code/cosmic_em_gravity.py:1163-1165` (verbatim print text):
> No Schwarzschild/horizon-radius expression r_s = 2GM/c^2 exists in Part 1; the
> Schwarzschild factor is [asserted] in the Two Rocks paper (4c1f9a4), so no
> kernel horizon radius is computed here.  [asserted]

Standard form, for reference only [supplied, textbook]: Newtonian escape ½v² = GM/r with v → c gives r_s = 2GM/c²; GR: g_tt ∝ 1 − r_s/r.

---

# Part 2 — Spherical rebuild from the two-rock core

## 2.1 Record respected
- Gauss count per shell: o_n = 2^(n−1); cumulative M_n = 2^n − 1 (141dabf). [derived in record]
- No 1/r² from the geometry; 4πρ² is [asserted] (4c1f9a4).
- No c and no force law from the geometry; Lorentz is ejected (0bab2d5, bbfd4ab).
- No map from shell index n to ρ is supplied.
- The kernel gives the weight per transfer at ρ. [supplied]
- Ring: 32 steps per half-cycle, Δρ = 1/16. [supplied; Δρ derived in two_rocks_core 3.5]

## 2.2 Postulate strip table

| # | Standard postulate | Core | Reduced to | Label |
|---|---|---|---|---|
| 1 | Infinity limit (escape to r → ∞) | compare energies at infinite radius | compare at the shell itself (count-out vs count-in at n or ρ). Cumulative-to-∞ version kept only as a check (2.5 ii-b) | core [supplied]; numerics [derived] |
| 2 | Continuum: metric, dr | smooth radial coordinate with line element | shell index n (integer counts) or ρ on the Δρ = 1/16 ring; no metric primitive; no n→ρ map | [derived: axiom has no metric]; ring [supplied] |
| 3 | c as constant | maximum speed; v → c | no transfer-rate primitive (counts per time); c is an SI reference, not produced | [derived] (Maxwell strip) |
| 4 | G as constant | coupling strength | kernel weight per transfer \|C(ρ)\|; λ cancels in every ratio used; G remains an SI reference | identification [asserted]; λ-cancel [derived] |
| 5 | M as mass | gravitating source | accumulated self-sourced count M_n | core [supplied]; identification [asserted] |
| 6 | ½v² = GM/r (Newtonian escape energy) | kinetic = potential at escape | count-out = count-in at the same shell | core [supplied]; candidate definitions tested (2.4–2.5) |
| 7 | v → c | escape speed reaches light speed | removed: no speed in the count frame (no time primitive) | [derived] |
| 8 | Energy, work | force × distance | (transfers moved) × (kernel weight difference): dimensionless. Force is ejected; distance needs a length reference. Energy as a count needs an external energy-per-count reference, same class as the cesium second | dimensionless form [derived]; "work is a count" [asserted] |
| 9 | Factor 2 in 2GM | from the ½ in ½v² | count ratios equal to 2: (1+M_n)/o_n = 2 exactly; o_(n+1)/o_n = 2 exactly; M_n/o_n → 2 | arithmetic [derived]; link to 2GM structural coincidence (2.7) |
| 10 | r_s in metres | 2GM/c² | not produced: needs a count-to-length reference | [derived] |
| 11 | Potential GM/r (inverse-square force) | 1/r² falloff | not from geometry; 4πρ² [asserted]; Mersenne share ∝ 2^−n | record |
| 12 | Singularity at r = 0 | curvature divergence | counts finite at every finite n; \|C(0)\| = λ finite | finite values [derived]; "information compresses and stays" [asserted] |

## 2.3 Count balance: what "own + accumulated" gives
- Per-shell outgoing count o_(n+1) = M_(n+1) − M_n = 2^n. [derived]
- Own + accumulated at shell n: 1 + M_n = 2^n. [derived; "own = 1 count" reads the core's "transfer's own count" as one transfer, asserted]
- **Identity:** o_(n+1) = 1 + M_n for every n (checked n = 1…60). This is the Mersenne recurrence M_(n+1) = 2M_n + 1 rewritten. [derived]
- So count-out = count-in holds at **every** shell. The balance does not select a shell. [derived]

## 2.4 Count-only crossing table (definition (i))

| n | o_n | M_n | o_(n+1) | (i-a) o_(n+1)/M_n | (i-b) o_(n+1)/(1+M_n) | (i-v) o_(n+1)/(o_n+M_n) | M_n/o_n | (1+M_n)/o_n |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 2 | 2.000000 | 1 | 1.000000 | 1.000000 | 2 |
| 2 | 2 | 3 | 4 | 1.333333 | 1 | 0.800000 | 1.500000 | 2 |
| 3 | 4 | 7 | 8 | 1.142857 | 1 | 0.727273 | 1.750000 | 2 |
| 4 | 8 | 15 | 16 | 1.066667 | 1 | 0.695652 | 1.875000 | 2 |
| 5 | 16 | 31 | 32 | 1.032258 | 1 | 0.680851 | 1.937500 | 2 |
| 7 | 64 | 127 | 128 | 1.007874 | 1 | 0.670157 | 1.984375 | 2 |
| 10 | 512 | 1023 | 1024 | 1.000978 | 1 | 0.667101 | 1.998047 | 2 |
| 12 | 2048 | 4095 | 4096 | 1.000244 | 1 | 0.666775 | 1.999512 | 2 |

Results [derived]:
- (i-a) count-in = M_n: ratio = 2^n/(2^n − 1) = 1 + 1/(2^n − 1) > 1 at every finite n; → 1 only as n → ∞ (n = 40: excess 9.09e−13). **No finite crossing.** λ not involved.
- (i-b) count-in = own + accumulated (the supplied definition): ratio ≡ 1 at every n. **Identity, no unique shell.**
- (i-v) count-in = o_n + M_n (variant added under the sealed "variants" clause; double-counts o_n, which is already inside M_n): ratio = 1 at n = 1 only, < 1 after, → 2/3. Crossing at n = 1 is a product of the double count. **Not a geometric horizon.**

## 2.5 Kernel-weighted crossing table (definition (ii)); λ cancels in all

(ii-a) Shell-local step: count-out = |C(ρ+Δ)| (outward neighbour weight), count-in = |C(ρ)| (own weight). R2 = |C(ρ+Δ)|/|C(ρ)| = [(1+2ρ+2Δ)/(1+2ρ)]·e^(−Δ/3).
Closed form for R2 = 1: ρ* = [2Δ/(e^(Δ/3) − 1) − 1]/2. [derived]

| Δ (source) | ρ* (closed form) | numeric, λ = 0.001 | numeric, λ = 1 |
|---|---|---|---|
| 1/16 (supplied ring step) | 2.468859 | 2.468859 | 2.468859 |
| 1/4 (lobe, supplied landmark) | 2.376736 | 2.376736 | 2.376736 |
| 1 (unit intrusion depth, supplied) | 2.027726 | 2.027726 | 2.027726 |
| Δ → 0 | 2.5 (= 1/(1/3) − 1/2, the \|C\| peak) | — | — |

R2 > 1 for ρ < ρ*, R2 < 1 for ρ > ρ* (e.g. Δ = 1/16: R2(1) = 1.020190, R2(3) = 0.996871). [derived]

(ii-a′) Mersenne × kernel, **conditional on the chosen map n = ρ** (the map used in 4c1f9a4 R-4; not supplied): out = o_(n+1)|C(n+1)|, in = (1+M_n)|C(n)|. By the identity 2.3 the counts cancel and out/in = |C(n+1)|/|C(n)| = [(2n+3)/(2n+1)]e^(−1/3): n = 1: 1.194219; n = 2: 1.003144; n = 3: 0.921255; n = 4: 0.875760. Crossing between n = 2 and n = 3. [derived; map asserted]

(ii-b) Cumulative to infinity (kept as a check of postulate 1): out(ρ) = ∫_ρ^∞ |C|, in(ρ) = ∫_0^ρ |C|. ∫_0^∞ (1+2x)e^(−x/3)dx = 21; ∫_0^ρ = 21 − (21 + 6ρ)e^(−ρ/3). Crossing at ρ_m = 4.594829 (median of |C|). Ring-sum version (Δρ = 1/16): between ρ = 4.5000 and 4.5625. [derived] Uses the infinity the core calls an artifact.

(ii-c) Signed (complex) cumulative: |∫_ρ^∞ C| vs |∫_0^ρ C|. Sign changes on (0, 40] at ρ ≈ 1.0398, 3.6202, 5.1468, 7.9572, 8.7800. Multiple crossings; no unique shell. [derived]

## 2.6 Verdict per sealed rule
- **Count-only (i): no horizon index.** The supplied own + accumulated balance is an identity at every shell (2.3); the M_n version crosses only as n → ∞. [derived]
- **Kernel-weighted (ii-a): a finite, λ-free, dimensionless crossing exists**, ρ* = 2.468859 at the supplied ring step Δρ = 1/16. Its location uses only the kernel coefficients (2, 1/3) and the supplied ring step, so it meets the sealed location rule. Qualifications:
  - The identification count-out = |C(ρ+Δ)|, count-in = |C(ρ)| is [asserted] (a candidate definition, not supplied).
  - ρ* depends on Δ (2.4689 / 2.3767 / 2.0277 for 1/16 / 1/4 / 1); Δ → 0 gives the magnitude peak ρ = 2.5, which is fixed by the kernel coefficients and is not derived from the axiom (two_rocks_core 4.2).
  - The phase πρ/2 does not enter (|C| only).
  - **Orientation is inverted relative to Schwarzschild:** inside ρ*, outgoing weight exceeds own weight (net outward); outside ρ*, own weight exceeds outgoing (held). The Schwarzschild interior is the trapped side. [derived]
- (ii-b) and (ii-c) are λ-free but either use the infinity limit (ii-b) or give several crossings (ii-c).
- **Radius in metres: none.** Every crossing is a dimensionless ρ or an index n. A length needs a count-to-length reference, external like the cesium second. [derived]
- **Answer to the test:** count-out = count-in at the same shell, with the supplied count definition, does **not** produce a horizon; it holds everywhere. A dimensionless horizon-like crossing appears only after adding the asserted kernel-weight identification, and it sits at the kernel magnitude peak with inverted orientation. No inserted SI constant is used; no metres result.

## 2.7 Factor-2 check
- (1+M_n)/o_n = 2^n/2^(n−1) = 2 exactly at every n. [derived]
- o_(n+1)/o_n = 2 exactly. [derived]
- M_n/o_n = 2 − 2^(1−n): 1, 1.5, 1.75, 1.875, …, → 2 (n = 12: 1.999512). [derived]
- In the standard form, the 2 in r_s = 2GM/c² comes from the ½ in ½v². No step here maps a count ratio to that ½. **Structural coincidence.** [asserted link; arithmetic derived]

## 2.8 Escape energy at the shell
- "Work to move a transfer outward" needs force × distance. Force is ejected; distance needs a length reference. [derived from record]
- At the shell, the dimensionless remainder is (transfers moved) × (weight difference |C(ρ)| − |C(ρ+Δ)|). Energy as a count is [asserted]; the energy-per-count reference (J per count) stays external, same class as the cesium second. [derived: dimensions]
- "GM/c² is that balance written in SI" [supplied]: G, M, c enter only as SI references; no count expression for GM/c² is derived. [derived: none produced]

## 2.9 Numerical record (compute_out.txt, abbreviated)
- identity o_(n+1) = 1 + M_n, n = 1…60: True.
- ρ* (Δ = 1/16) = 2.468859; (1/4) = 2.376736; (1) = 2.027726; identical at λ = 1.
- ∫_0^∞ (1+2x)e^(−x/3)dx = 21.0; median ρ_m = 4.594829.
- complex-cumulative sign changes: 1.0398, 3.6202, 5.1468, 7.9572, 8.78.

## 2.10 Open hinges
- H1 Count-to-length reference (needed for r_s in metres). Not supplied.
- H2 Energy-per-count reference (needed for "escape energy"). Not supplied.
- H3 Map n → ρ. Not supplied; (ii-a′) uses n = ρ as a choice.
- H4 Definition of count-out/count-in that singles out one shell. The supplied definition gives an identity.
- H5 Orientation: kernel crossing traps the outer side, opposite to the Schwarzschild interior.
- H6 Δ choice: ρ* depends on the comparison step.
- H7 "No singularity — information compresses and stays" [asserted]: counts are finite at finite n and |C(0)| = λ is finite, but no information measure is defined.
- H8 λ = 0.001 [asserted]; cancels in every ratio here.

## 2.11 Record conflicts
- R1 two_rocks_core 6.4 calls the Schwarzschild factor "transfer feeding back into its own count (the Mersenne rule running on itself)". Here, the same recurrence makes count-out = count-in an identity at every shell, so it cannot single out a horizon. Both statements stand in the record; 6.4 is unchanged.
- R2 cosmic_em_gravity.py:1163-1165 states no kernel horizon radius is computed. This file computes dimensionless kernel crossings (2.5) but no radius; the code is unchanged.
- R3 Supplied core: "compares at the shell itself" vs (ii-b), which needs ∫ to ∞; (ii-b) is reported as a check only.
