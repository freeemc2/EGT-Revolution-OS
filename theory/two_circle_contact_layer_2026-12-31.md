# Two-circle contact layer (2026-12-31)

Sealed before computation in the local run folder; sha256 df56b2dbce33a8d9ba5b64ce36b88c7cbd5e1502bda87b87c954503625034e40.
Given frame, stated once: two circles, radii R1 >= R2 > 0, centre separation D; rho = R2/R1 <= 1, x = D/R1. No radius or depth is fed in. Sweep over rho in {1, 4/5, 2/3, 1/2, 1/3, 1/5, 1/10}, 1001 separations each. All results DERIVED; no FITTED quantities. Source: intersection of the two circle equations. Literal values are in the local findings file.
Prior-work search: no earlier two-circle overlap derivation found in EGT-Revolution-OS or claude-memory, including a re-check for changes since the preceding search.

## Geometry
Hc denotes the half-turn constant. The radical line is at X = a = (D^2 + R1^2 - R2^2)/(2D); b = D - a. The common chord L satisfies L^2 = (-D+R1+R2)(D+R1-R2)(D-R1+R2)(D+R1+R2)/D^2. theta1 and theta2 are half the central angles of the two arcs bounding the lens.
For R1 - R2 < D < R1 + R2, adding the two circular segments gives A_ov = R1^2 theta1 + R2^2 theta2 - D L/2.
For 0 <= D <= R1 - R2, A_ov = Hc R2^2. For D >= R1 + R2, A_ov = 0.
Differentiating at an intersection point gives dA_ov/dD = -L exactly. Vertical-slice quadrature independently agrees with the closed form.

## Answers
1. Q1. No bounded transfer ratio is constant within 1/20 relative variation over at least half the contact range for every rho. The predefined quantity (dA_ov/dD)/L = -1 is constant for every rho during partial overlap. Also sin(theta1)/sin(theta2) = rho, and theta1/theta2 = 1 for equal circles only. Under full containment the area ratios are trivially constant; this plateau covers at least half the sweep only for rho <= 1/3.
2. Q2. All four area ratios — A_ov/A_small, A_ov/A_large, A_ov/(A1+A2) and A_ov/(A1+A2-A_ov) — are constant under full containment and strictly decrease during partial overlap. For rho < 1, theta1/theta2 increases from 0 at internal tangency to rho at external contact. For rho < 1, L/(2R2) and theta1 rise from internal tangency to x = sqrt(1-rho^2), where L = 2R2, and then fall to zero. A_ov/L^2 decreases throughout partial overlap. No shared-area ratio grows with separation.
3. Q3. The overlap vanishes at D = R1 + R2. With h = R1 + R2 - D -> 0+, A_ov/R1^2 ~ (4/3) sqrt(2 rho/(1+rho)) (h/R1)^(3/2). For rho < 1, full containment ends at D = R1 - R2. With e = D - (R1-R2) -> 0+, (A_small-A_ov)/R1^2 ~ (4/3) sqrt(2 rho/(1-rho)) (e/R1)^(3/2). At both points the area and its first derivative are continuous, and the first derivative is zero.
4. Q4. The circle layer does not select the old integer reference or nearby values. Every bounded predefined ratio is at most Hc. For rho < 1, A_ov/L^2 diverges near internal tangency and passes through every positive value, including that reference; such a crossing is an observation only.

Conclusion: the two-circle geometry has a clean closed form and clean endpoint powers, but no constant transfer ratio common to all radius ratios.

## Seal scores
Q1 HIT, with a qualification about additional constants for restricted cases. Q2 PARTIAL: area ratios decay as predicted, but A_ov/L^2 goes to zero at external contact, contrary to the sealed prediction. Q3 HIT. Q4 PARTIAL: no bounded ratio approaches the reference, but the divergent ratio passes through it.

No promotion to other shapes was made.
