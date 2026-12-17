# Address-reassignment seam test (t134u, 2026-12-17)

Seal: predictions sealed in PRESEAL.md (2026-12-17 06:31:29 EST, sha256 c001f64be58d601f78964981a1d2a714b9e012a8244dddcc8e0cdbee457ba8b2) before any repo file was read or any code was run. Check script: address_seam_check.py (Fraction + sympy, no floats), run.log: 1,739,824 exact checks, 0 failures.

Status of the hypothesis: the t134u position (transfer is the sphere, no spacetime, transaction = snapshot, gravity = counting effort of assembled mass) is tested here as a working hypothesis inside the EGT framework, not accepted as canon.

Labels: DERIVED, SUPPLIED (BASE POSTULATE) for B1 to B6, SUPPLIED (EXTRA) for any rule beyond the six, EJECTED. No ASSERTED.

Conservative reading (one line): a "completed merge" is the strict two-rocks merge (both addresses occupied before the move, the read address empties); moves into an empty address (relocation, allowed by M2 as written) and fractional transfers are run only as labeled successors.

## 0. Floor and mechanism (built on 898cec2, not repeated)
- B1 to B6 SUPPLIED (BASE POSTULATE): the six postulates of code/two_rocks_silicon.py lines 7 to 12, exactly as fixed in theory/layered_rebuild_2026-12-17.md section 1 (two states, one rotation transfer, unit-norm invariant, coupling C(r) as written with no prefactor, scale invariance on structure, the (1 + 2N) binary tree).
- M1, M2 mechanism: two hands, non-negative integer counts, emptying merge T(a_from -> a_to): (q_from, q_to) -> (0, q_from + q_to).
- Address set A: N labels, no adjacency, no metric before any move.
- X1 SUPPLIED (EXTRA): the strict reading of "completed merge" (both addresses occupied). It is a reading choice, so it is counted.

## 1. Seam 1: transaction-as-sphere and return path
- D1 DERIVED: one completed merge is an open directed edge. Its oriented 1-chain has boundary (−1 at a_from, +1 at a_to), never 0 (all q_from 1..40, q_to 0..40). The count flux obeys discrete continuity: boundary of the flux chain = change in counts = (−q_from, +q_from), so the flux chain is closed only for the null move q_from = 0.
- D2 DERIVED: the only 2-address return (a1 -> a2 then a2 -> a1) has net oriented chain 0 (pure erasure, zero circulation). It restores the snapshot only when q_to = 0 at the start: 30 of 930 start states restored, 900 not. The merge is not injective: Q + 1 states map onto (0, Q) (checked Q = 17), so no return can recover the read address's prior count.
- D3 DERIVED (forest theorem): under strict merges the co-participation graph is always a forest, and a complete history is a spanning tree with N − 1 edges. Exhaustive over every ordered strict history, N = 2..6 (2 + 12 + 144 + 2,880 + 86,400 = 89,438 histories) plus two unequal start profiles at N = 4. Reason: each live address heads exactly one component, and a merge joins two different components. So no closed return path exists at any length under strict merges.
- D4 DERIVED (M2-as-written successor, relocation allowed): the minimal nonzero closed oriented chain needs 3 addresses and 3 moves (a1 -> a2, a2 -> a3, a3 -> a1); 2 addresses give none up to 5 moves. Every cyclic history contains at least one relocation into an empty address (5,058 of 5,058 cyclic histories, N = 3, 4, up to 4 moves), and 540 acyclic histories are equally legal.
- D5 DERIVED (fractional successor, unit transfers, both stay occupied): a 3-cycle restores the snapshot exactly with nonzero circulation (base counts 2..11), and the two opposite circulations give the identical end snapshot. Circulation is invisible in any snapshot; it lives only in the transaction record.
- D6 DERIVED: binary transactions generate only edges (1-cells). Under a clique-fill rule, no transaction graph on 5 or fewer addresses gives a 2-sphere (0 of 1,096 graphs have rational Betti numbers (1, 0, 1)); the minimal one is the octahedron graph: 6 addresses, 12 pair transactions, 8 filled triangles, Euler number 2.
- X2 SUPPLIED (EXTRA): a closure/return rule (which cyclic sequence occurs, using relocation or fractional moves).
- X3 SUPPLIED (EXTRA): the clique-fill (face) rule that turns transaction triangles into 2-cells.
- E1 EJECTED: "each completed merge traces a closed path". Broke at step 1 (D1): the boundary of a single transaction is nonzero.
  - Successor 1 EJECTED: 2-address return as the closing leg (D2: erasure, zero circulation, snapshot not restored).
  - Successor 2 EJECTED: flux closure (D1: closed only for the null move).
  - Successor 3 DERIVED (earns, narrow): the participating set {a_from, a_to} is exactly the boundary of the transaction edge, a 0-sphere (two points). This is the only sense in which one transaction is a sphere; it has no interior, radius or curvature.
  - Successor 4 DERIVED with X2: 3-address cycles (D4, D5).
- E2 EJECTED: "address reassignment alone forces a return path". Broke at D3 (strict merges are acyclic at every length) and D4 (under M2 as written, acyclic histories are equally legal).
  - Successors: relocation cycle (earns with X2), fractional cycle (earns with X2), erasure (killed, D2).
- E3 EJECTED: transaction-as-sphere as a closed surface. Broke at D6: transactions are binary, so 2-cells need X3.
  - Successors: 0-sphere reading (earns, E1 successor 3); flag fill (earns at 6 addresses with X3); solid 4-address fill (killed: the complete 4-address flag complex is contractible, Betti (1, 0, 0), inside the 1,096-graph scan).

## 2. Seam 2: distance and reading order
- D7 DERIVED: before any move, S_N acts with one orbit on ordered distinct address pairs (N = 2..7), so the only S_N-invariant metric is the discrete one (every distinct pair at distance 1). No geometry before the move: confirmed.
- D8 DERIVED: after strict histories, co-participation distance is a metric (symmetry and triangle inequality on every triple) and a tree metric (four-point condition with constant 0 on every quadruple), and it depends on which history happened: 2 distinct distance shapes up to relabeling at N = 4, 3 at N = 5. Consistent with the 898cec2 tree metric.
- D9 DERIVED: Hamming distance on snapshot vectors is a metric (41 snapshots from start (1, 2, 3, 4), all pairs and triples). It is a distance between snapshots, not between addresses.
- D10 DERIVED (reading order, strict): every snapshot set from a strict history has exactly one reading order in which consecutive snapshots differ by one legal merge (3,036 of 3,036 sets, N = 3..5, all permutations tested). Occupancy drops by one per legal step, so the snapshots carry their own order.
- D11 DERIVED: permuting the transaction list: 22,050 of 70,008 reorders stay legal (N = 3..5); every legal reorder gives the same final snapshot (0 differ). The unordered co-participation edge set is reorder-invariant by construction.
- D12 DERIVED (fractional successor): the reversed reading of a unit-transfer sequence is legal (4 of 4 base counts), so under fractional transfer the reader's order is free.
- D13 DERIVED: on a relocation chain (the only history graph a chain of reassignments builds), unit injection with a grounded end gives a linear potential V(k) = L − k (Kirchhoff exact, L = 2..39); V·k is not constant for L of 4 or more, so no 1/R.
- X4 SUPPLIED (EXTRA): a 3D address adjacency (Z^3 or an embedding rule) for 1/R and 3D distance.
- E4 EJECTED: a history-independent metric from pure reassignment. Broke at D7 (before moves only the discrete metric) and D8 (after moves the metric is the history's own graph).
  - Successors: co-participation distance (earns, history-dependent), merge-tree distance (earns, 898cec2), Hamming (earns, on snapshots only).
- E5 EJECTED under the strict reading: "order of reading is the reader's reference choice". Broke at D10: only one reading order is a legal transaction chain; the other orders exist as readings but not as chains of merges.
  - Successors: fractional transfer (earns, D12, order free); transaction reorders (partial: 22,050 of 70,008 legal, final snapshot invariant, D11); co-participation edge set (earns, invariant).
- E6 EJECTED: 1/R or 3D distance from address reassignment plus B1 to B6. Broke at D3 (a strict history graph is a forest, so it never contains the 4-cycles of a Z^3 cell) and at D13 / 898cec2 E2 (chain potential linear, tree potential 2^−k).
  - Successors: chain (killed), tree (killed), supplied Z^3 adjacency (earns, X4).

## 3. Seam 3: two-count gravity/EM and counting effort
Body: N unit counts assembled at one address by N − 1 strict merges.
- D14 DERIVED: cross term of each counting effort when two separately assembled bodies (N1, N2) are counted together (N1, N2 = 1..60): pairwise comparisons N(N−1)/2 give exactly N1·N2; merges N − 1 give 1; tree nodes 2N − 1 give 1; depth ceil(log2 N) rises by at most 1. Only pairwise counting gives the bilinear product form.
- D15 DERIVED: weighting cross pairs by the 898cec2 tree potential 2^−d (d = leaf distance after joining the two trees at a new root) gives exactly 1/4 for every pair of full binary tree shapes with up to 7 leaves each (38,809 shape pairs), by the Kraft equality (sum of 2^−depth over leaves = 1). That count is blind to body size.
- D16 DERIVED (given X5, X6): one pairwise sweep over cross pairs yields two counts of the same structure: the mass count N1·N2 (unit weight) and the signed count q1·q2 (sum of s_i·s_j = (sum s_i)(sum s_j), all sign vectors up to 7 by 4 units). The "two counts of one structure" part of the hypothesis earns.
- D17 DERIVED: |q1·q2| is at most N1·N2 for every composition, so the EM count never exceeds the mass count. The ratio q^2/N^2 takes 24 values over compositions with N up to 12, maximum 1: it is set by composition, not by the mechanism.
- D18 DERIVED: for identical bodies both products are non-negative: unit signs (square), the 898cec2 charge functional 2·Im(conj(a_0)·a_1) on 1,089 Gaussian-rational states (square), and Re C at equal merge count r (square, r = 0..40, at the flat and the doubled phase rate). Re C changes sign with r but not between identical bodies.
- X5 SUPPLIED (EXTRA): the pairwise-comparison counting rule.
- X6 SUPPLIED (EXTRA): a per-unit sign s_i (two species).
- X7 SUPPLIED (EXTRA): the sign-to-interaction map (which non-negative product repels, which attracts).
- X8 SUPPLIED (EXTRA): a per-pair weight ratio between the two counts (the G versus K_EM slot).
- X9 SUPPLIED (EXTRA, external measurement): the measured EM-to-gravity ratio for two protons, about 10^36.
- X10 SUPPLIED (EXTRA, carried from 898cec2 X1): reading the B4 argument r as merge count.
- E7 EJECTED: one structure giving a repelling count and an attracting count without supply. Broke at D18: for identical bodies both counts are non-negative, so opposite readings need X7.
  - Successors: Re C sign (flips with r, not with identity: killed); charge functional (square: killed); supplied sign map (earns, X7).
- E8 EJECTED: inter-body Q1·Q2/R from counting effort. Broke at D14 (merges and nodes give a constant cross term) and at the R step: the pairwise product N1·N2 carries no separation.
  - Successors: tree-distance weight (killed: D15 size-blind 1/4, and the cross distance is locked to the bodies' own depths, so separation is not a free variable); relocation-chain distance (killed, D13 linear); supplied Z^3 (earns, X4).
- E9 EJECTED: a derived ratio between the gravity count and the EM count. Broke at D17: with unit weights the mass count is never smaller than the EM count, which is the opposite direction from X9.
  - Successors: unit weights (killed, inverted hierarchy); 2^−d weights (killed, size-blind); supplied per-pair weight (earns, X8).

## 4. Seam 4: the large-body contact slot A_slot
- D19 DERIVED: integers selected (unique minimum, extremum or period, not a free index) by closure plus B1 to B6: 2 (one transaction), 3 (minimal closed cycle, D4), 6, 12 and 8 (minimal flag 2-sphere: addresses, transactions, faces, D6), 3 (integer peak of |C(r)|; the exact stationary point of the B4 magnitude is r = 5/2), 8 (phase period in r as written), 4 (commutation period, 898cec2). Largest selected value: 12.
- D20 DERIVED: with X10, the conditional tree values at the B4-selected levels (r = 3 merges: 7 nodes, 4 leaves; phase-period depth: 256 leaves, 511 nodes; 8) do not include A_slot.
- D21 DERIVED: A_slot lies in exactly one tested free-index family, the merge-tree edge count 2N − 2, at one index N_slot. It is not a node count 2N − 1, a pair count N(N−1)/2, a partition number p(N) for N below 60, a complete-tree node or automorphism count, or a cross-polytope edge count. Strict histories exist for every N from 2 to 6 with N − 1 merges each, and the mechanism is scale-free (sweep track 4), so nothing selects N_slot.
- X11 SUPPLIED (EXTRA): the index N_slot, equivalently A_slot itself.
- E10 EJECTED: A_slot DERIVED from address-reassignment closure plus B1 to B6. Broke at D19: the largest selected integer is 12; A_slot appears only as a member of a free-index family (D21).
  - Successors: closed transaction-sphere counts (killed); tree counts at P4-selected levels with X10 (killed, D20); S_N orbit and partition counts (killed); edge-count family (earns membership only, index supplied).

## 5. What derives now versus 898cec2, and what still breaks
NEW (not in 898cec2): D1 to D6 (open edge, erasure, forest theorem, minimal 3-cycle needs relocation or fractional moves, circulation invisible in snapshots, minimal flag sphere 6/12/8 and the 0-sphere reading), D7 (no geometry before the move), D10 to D12 (strict snapshots carry one legal reading order; fractional ones do not), D14 to D17 (only pairwise counting gives N1·N2; tree-weighted cross count is a size-blind 1/4; EM count never exceeds mass count), D19 to D21 (A_slot sits in the edge-count family at an unselected index).
STILL breaks: closed path per transaction (E1, step 1), forced return (E2), sphere as surface (E3), history-free metric (E4), free reading order under strict merges (E5), 1/R and 3D (E6), repel/attract from one structure (E7), Q1·Q2/R (E8), the G versus K_EM ratio (E9), A_slot (E10).

## 6. Tally and hygiene
21 DERIVED / 17 SUPPLIED (6 BASE POSTULATE B1 to B6, 11 EXTRA X1 to X11; mechanism M1, M2 not counted) / 0 ASSERTED / 10 EJECTED. 1,739,824 exact checks, 0 failures. 10 nulls, each with at least 3 successors run to an earn or kill; 0 open items.
Preseal score: 12 held (S1a, S1b, S1d, S2a, S2b, S2c, S2e, S3a, S3b, S3c, S3d, S4a), 2 partial (S1c: the 3-cycle minimum held, but under strict merges no cycle exists at all; S2d: edge-set invariance held), 1 missed (S2d: predicted that reordering changes the final snapshot; every legal reorder keeps it). Not predicted: D3, D5, D10, D15, D17, D21.
Hygiene scan (oriented_binder hygiene_scan.py): this file 0 hits. PRESEAL.md has 1 hit (line 13: the address label written as a single lowercase letter in the written 3-cycle of S1c; an address name, not the banned symbol). PRESEAL.md is sealed and left unedited.
