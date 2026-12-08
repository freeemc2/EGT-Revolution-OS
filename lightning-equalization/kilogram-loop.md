# The Kilogram Loop: Circular Definitions in the Mass Scale

**Brian Tice Sr.**
Axion Resonance Labs
lightning-equalization
2026-12-08
Revision: spherical rebuild of the 2026-11-03 flat-frame version (phase pi*rho/4 retired (flat-frame); spherical phase pi*rho/2). Sections 1-3 and 5 unchanged from 2026-11-03. 2026-12-08 regate: attribution neutralized; §3.2 α loop-count line retired.

## Abstract

The gravitational constant formula G = H0^2 * r_star^3 * m_Planck / (pi * m_electron * M_sun) contains five inputs. Three of them — G itself, M_sun, and m_Planck — are defined in terms of G. The formula is therefore circular: it is satisfied for any value of G because G is built into both sides. The 99.95% match previously reported is a loop artifact, not a derivation. This paper strips each input to raw observables (counts, ratios, angles, frequencies) and rebuilds from that base.

## 1. The Five Loops

1. **G on both sides.** m_Planck = sqrt(hbar*c/G). Any formula using m_Planck to compute G uses G to compute G.
2. **M_sun depends on G.** Solar mass is computed from Kepler's third law rearranged with G: M = 4*pi^2*a^3/(G*T^2). The input presupposes the output.
3. **m_Planck routes through G.** Same as loop 1, via the definition above.
4. **H_zero assumes Friedmann.** Converting redshift to distance requires the Friedmann equations, which assume general relativity, which assumes G.
5. **m_electron rides the kilogram.** The kilogram was redefined in 2019 through Planck's constant, so electron mass inherits that anchor.

## 2. The Raw Base

Five inputs that are either pure ratios or countable quantities:

- Orbital period ratios (T1/T2) — counts against atomic time
- Parallax angles — raw angle measurements
- Fine-structure constant — frequency ratios from atomic spectra
- Cesium hyperfine frequency — 9,192,631,770 Hz, a count
- Charge-to-mass frequency ratios from Penning traps — field cancels

No G. No GR. No solar mass. No kilogram.

## 3. The Five Rebuilds

### 3.1 Orbital period ratios
Kepler's third law in ratio form: (T1/T2)^2 = (a1/a2)^3. No G. Earth's year = 365.25 days (atomic definition). Mars sidereal year = 686.98 days. Ratio = 1.88. Cube root of ratio squared = 1.52 — Mars at 1.52 AU, matching radar ranging. Period ratio plus parallax angle gives length ratio from geometry alone.

### 3.2 Fine-structure constant
Measured from hydrogen line frequency ratios. Rydberg constant over c gives alpha^2/(hbar*c). Quantum Hall route: h/e^2 = alpha * mu_0 * c. Both are ratio measurements. Spherical frame: the fine-structure constant is a lens fraction read at a specific shell depth, not a counted loop sum; 137 as a loop-sum count is retired (flat-frame artifact).   [asserted] — no derivation from the spherical kernel exists in the repo yet.

### 3.3 Speed of light
Defined as 299,792,458 m/s; the meter is defined as the distance light travels in 1/299,792,458 s. Circular by construction. The raw observable underneath is the cesium hyperfine tick: 9,192,631,770 counts per second. Time is a count. Length is count times a defined conversion.

### 3.4 Electron-proton mass ratio
m_e/m_p ≈ 1/1836. From Penning trap cyclotron frequency ratios. Charge-to-mass ratios are frequency-over-field; the field cancels. Pure number from counting frequencies. No kilogram.

### 3.5 Parallax angles
One arcsecond = 1/3600 degree. Sirius parallax = 0.379". Similar triangles give distance ratio from angle in. Geometry, not gravity.

## 4. Kernel Evaluation on the Raw Base — Spherical Rebuild

C(rho) = lambda * (1 + 2*rho) * exp(-rho/3) * exp(i*pi*rho/2), lambda = 0.001   [supplied] (form given for this rebuild, t71u). Lambda status: see Section 6, item 3.

- |C(1)| = 0.001 * 3 * exp(-1/3) = 2.14959e-3   [derived]
- |C(2.5)| = 0.001 * 6 * exp(-5/6) = 2.60759e-3   [derived] (peak, zero derivative: d/drho[(1+2rho)e^(-rho/3)] = 0 at rho = 2.5)
- |C(1)|^2 = 4.62075e-6   [derived]
- |C(2.5)|^2 = 6.79952e-6   [derived]
- Magnitude kernel without lambda: (1+2*1)e^(-1/3) = 2.14959; (1+2*2.5)e^(-5/6) = 2.60759   [derived]
- Squared magnitude kernel without lambda: [(1+2*1)e^(-1/3)]^2 = 4.62075 ≈ 4.62; [(1+2*2.5)e^(-5/6)]^2 = 6.79952 ≈ 6.80   [derived]
- Phase: pi*rho/2 = pi/2 at rho = 1 (quarter-turn); 5*pi/4 at rho = 2.5   [derived]
- The phase factor e^(i*pi*rho/2) has modulus 1, so replacing the retired (flat-frame) phase pi*rho/4 with pi*rho/2 changes no magnitude.   [derived]
- The 2026-11-03 printed values C(1) = 4.62 and C(2.5) = 6.80 match the squared magnitude kernel without lambda, not |C| with lambda. They are unchanged under the spherical phase.   [derived]
- A_EGT: the 2026-11-03 text gives only "A_EGT = 8 from the phase step pi/4 alone — no fitted constants". No formula for A_EGT is written in the paper. The reading A_EGT = 2*pi / (phase step) reproduces the stated 8: 2*pi/(pi/4) = 8 [asserted reading; arithmetic derived]. Under that reading, with the spherical phase step pi/2: A_EGT = 2*pi/(pi/2) = 4.   [derived, given the reading]
- A_EGT = 16 from the phase step pi/2 (doubled from 8).   [supplied]
- Conflict: the reading A_EGT = 2*pi/(phase step) gives A_EGT = 4 under pi/2, not 16; 16 follows only if A_EGT is proportional to the phase step (e.g. A_EGT = (phase step) * 32/pi: (pi/4)*32/pi = 8, (pi/2)*32/pi = 16), a relation this paper does not state.   [derived]
- Retired (flat-frame): C(rho) = (1 + 2*rho) * exp(-rho/3) * exp(i*pi*rho/4); A_EGT = 8.

The kernel stands on its own from the clean base.

## 5. The 99.95% — Retired

m_Planck is defined as sqrt(hbar*c/G). Any formula using m_Planck to compute G is circular. Stripped of that loop, no G-free path to the 99.95% number exists from the raw base. The kernel is intact; the match was an artifact.

## 6. Open Items

1. Kernel evaluation against each raw-base observable in full numerical detail.
2. Whether the EGT framework can derive any of the five raw inputs from first principles rather than accepting them as measured.
3. Lambda status: lambda = 0.001 carried as [supplied]; an internal 2026-12-08 record lists it as unratified; open.
4. r_opt = 2.5 is a fixed input, not derived.   [asserted]
5. A_EGT definition: the paper states A_EGT = 8 "from the phase step pi/4 alone" without a written formula. Whether A_EGT = 2*pi/(phase step) (giving 4 under pi/2) or A_EGT proportional to the phase step (giving 16) is not settled by the text. 16 is [supplied]; the 2*pi/(phase step) reading gives 4 [derived, given the reading; the reading itself is asserted].
6. Count/geometry bridge: Sections 1-3 and 5 are count-based and unchanged. No bridge from the raw-base counts (Sections 2-3) to the kernel coordinate rho, or from the kernel to A_EGT, is stated in this paper.   [asserted]
7. Printed-value convention: the 2026-11-03 C(1) = 4.62 and C(2.5) = 6.80 are the squared magnitude kernel without lambda; the lambda-weighted magnitudes are 2.14959e-3 and 2.60759e-3. Which convention the paper intends is not stated.   [derived]

## References

[1] B. Tice, "A Discrete Two-Rock Field Theory With a Built-In Mass Gap," Axion Resonance Labs (2026).
[2] B. Tice, "The Seven Millennium Prize Problems Through the C(r) Framework," EGT Archive (2026-08-08).
