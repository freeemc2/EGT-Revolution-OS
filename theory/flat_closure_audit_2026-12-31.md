# Flat universe closure audit (2026-12-31)

Status: FLAT-LAYER. INCOMPLETE. Active as statements only: Two Rocks merge (count-conserving, no geometry), C(r) across the contact (a field, not a count), core reduction (geometry-agnostic), P4 (supplies C(r)), P5 (does not fix scale). Not active: integer counts set by C(r), the radius-to-radial-unit scale, a selected phase rate, and operational readings of P1, P2, P3 and P6. INCOMPLETE, never null.

Sealed before reading: PRESEAL.md, sha256 ed28d44d66fcb0662e23f731a409189bb7128f9aaae5e5d2fc858aac54f4eaf8. Conservative reading: the flat universe closes only if every quantity the system needs is fixed by canon or forced by the floor, with no free choice; anything else is a bolt-on. Hc denotes the half-turn constant. Existing records only; no new numbers on the open form of A_EGT.

## Verdict
The flat universe is not closed from the floor. All six gaps stay open.

| Gap | Verdict | Label | Evidence |
|---|---|---|---|
| G1 open form of A_EGT | open | EMPIRICAL INPUT | theory/a_egt_dot_x_audit_2026-12-28.md:12,16 prior closures checked, fractional marker unresolved; theory/stretched_sphere_frame_2026-12-30.md:21,37 empirical input, not emergent from overlap; :35 centred square-lattice disk counts congruent to 1 mod 4, so the integer base is not a centred disk count; :43 rounded value and geometric form ejected as derivations |
| G2 radius-to-radial-unit scale | open | DERIVED (absence) | theory/egt-main.tex:28-30 r dimensionless, no unit; theory/two_rocks_core_derivation_2026-12-08.md:144 shell index supplied; no canon line identifies r with a count or lattice unit |
| G3 count rule beyond the scale | open | DERIVED (absence) | prior record theory/cr_to_count_rule_2026-12-31.md: only forced integer is the boundary winding number, identically zero |
| G4 phase-rate conflict | open | MEASURED (conflict) | code/two_rocks_silicon.py:10 flat rate; claude-memory journal lines 3366 and 3384 spherical rate current; theory/spherical_promotion_2026-12-08.md:12 spherical rate asserted; canon files call phi free; theory/sphere_geometry_check_2026-12-27.md:11,28 records the conflict |
| G5 flat reading of P1, P2, P3, P6 | open | DERIVED (absence) | code/two_rocks_silicon.py:7-9,12 no flat-contact embedding; theory/sphere_geometry_check_2026-12-27.md:111-114 P6 tree has no spatial embedding |
| G6 flat closure possible at all | open | MEASURED (frame, logged) / DERIVED (count wall) | frame :17 flat universe is a snapshot with width and no depth; :18 sphere the only closed transfer; :20 cylinder retired; :41 ring-shrink wall for power-of-two rings; theory/all_scales_expansion_2026-12-11.md:17,107 finite closure from the pure primitive ejected |

## Candidate floor closures
- Merge unit, one count per cell: fixes cell size in count units, not the radius in radial units. Asserting the identification would be a bolt-on.
- Phase closure: the period is a period of r itself; equatorial closure leaves its integer m unselected (frame :38). It does not relate the radius to r.
- Open form from an integer count: centred disk counts bracket the integer base without equalling it; the one-dimensional extraction is a simulation ratio. Neither is forced.

No candidate is forced, so none was run through the full stack as derived. The system column stays undetermined.

## Root missing piece
Structural root, G6: the frame records the flat universe as a snapshot with width and no depth, and the sphere as the only closed transfer (frame :17-18, logged and supplied). On that record the flat layer does not close by itself.
Flat-layer root among system quantities, G2: the relation between the circle radius and the radial unit of C. Supplying it would let counts from C be defined, but would not fix G1, G4, G5 or G6.

## Seal scores
G1 HIT, G2 HIT, G3 HIT, G4 HIT, G5 HIT, G6 HIT. Root PARTIAL: the scale was predicted as root; the sealed alternative, G6, is the structural root, and the scale is the flat-layer root.

No promotion to three dimensions. Old constants were reference points only.
