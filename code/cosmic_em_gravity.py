#!/usr/bin/env python3
"""
cosmic_em_gravity.py
====================
The founding question at universal scale.

Scale ladder so far:
  solar_em_gravity.py   -> Sun as center, planets orbit
  galactic_em_gravity.py -> MW as center, stars orbit

This script: MW as one body among many. Local Group, superclusters,
observable universe. Same 7 parts, same rules: measured quantities only.

Findings from prior scales:
  Solar:    Parker spiral pi/4 at 1.04 AU (Earth). Hill spheres overlap.
  Galactic: Corotation at 1.04 R_corot (Sun). r_opt=2.5 marks bar end.

Does the pattern hold at cosmic scale?
"""

import numpy as np

# =====================================================================
# MEASURED CONSTANTS
# =====================================================================

c = 2.99792458e8           # m/s
G = 6.67430e-11            # m^3 kg^-1 s^-2
mu_0 = 4 * np.pi * 1e-7    # T m/A
k_B = 1.380649e-23         # J/K
sigma_SB = 5.670374419e-8  # W m^-2 K^-4 (Stefan-Boltzmann)

# Distance units
AU = 1.496e11
ly = 9.461e15
pc = 3.086e16
kpc = 1e3 * pc
Mpc = 1e6 * pc
Gpc = 1e9 * pc

# Time
Myr = 1e6 * 3.156e7
Gyr = 1e9 * 3.156e7

# Solar reference
M_sun = 1.989e30
L_sun = 3.828e26

# =====================================================================
# MILKY WAY — as a single object
# =====================================================================

M_MW = 1.5e12 * M_sun             # virial mass (total)
M_MW_baryonic = 6e10 * M_sun      # baryonic only
L_MW = 2.5e10 * L_sun             # bolometric luminosity
R_MW_virial = 200 * kpc           # virial radius
R_MW_disk = 15 * kpc              # optical disk
v_MW_rotation = 2.2e5             # m/s (220 km/s, characteristic)
B_MW = 6e-10                      # T (6 uG local field)

# MW spin angular momentum (approximate)
I_MW = 0.4 * M_MW_baryonic * R_MW_disk**2  # rough moment of inertia
omega_MW = v_MW_rotation / (8.2 * kpc)     # at Sun's radius
L_MW_spin = I_MW * omega_MW

# =====================================================================
# LOCAL GROUP
# =====================================================================

# Satellite galaxies of the MW (mass, distance from MW center)
mw_satellites = {
    'LMC':              (1.5e10 * M_sun,  50 * kpc),
    'SMC':              (6.5e9 * M_sun,   60 * kpc),
    'Sgr Dwarf':        (4e8 * M_sun,     16 * kpc),
    'Ursa Minor':       (2e7 * M_sun,     76 * kpc),
    'Draco':            (3e7 * M_sun,     82 * kpc),
    'Sculptor':         (2e7 * M_sun,     86 * kpc),
    'Fornax':           (1e8 * M_sun,    138 * kpc),
    'Leo I':            (2e7 * M_sun,    254 * kpc),
    'Leo II':           (7e6 * M_sun,    233 * kpc),
}

# Local Group members (mass, distance from MW)
local_group = {
    'MW':               (1.5e12 * M_sun,    0),
    'Andromeda (M31)':  (1.5e12 * M_sun,  780 * kpc),
    'Triangulum (M33)': (5e10 * M_sun,    860 * kpc),
    'LMC':              (1.5e10 * M_sun,   50 * kpc),
    'SMC':              (6.5e9 * M_sun,    60 * kpc),
    'IC 10':            (1e10 * M_sun,    660 * kpc),
    'NGC 6822':         (2e9 * M_sun,     460 * kpc),
    'NGC 185':          (1.3e9 * M_sun,   620 * kpc),
    'NGC 147':          (1.1e9 * M_sun,   676 * kpc),
}

M_local_group = 5e12 * M_sun      # total mass estimate
R_local_group = 1.5 * Mpc         # radius (~3 Mpc diameter)
L_local_group = 5e10 * L_sun      # rough total luminosity (MW + M31 dominate)

# MW-M31 dynamics
d_M31 = 780 * kpc                 # separation
v_M31_approach = 1.1e5            # m/s (110 km/s toward each other)
t_merger = 4.5 * Gyr              # estimated merger time

# =====================================================================
# SUPERCLUSTERS AND COSMIC STRUCTURE
# =====================================================================

# Virgo Cluster
d_Virgo = 16.5 * Mpc
M_Virgo = 1.2e15 * M_sun          # virial mass
R_Virgo = 2.2 * Mpc               # virial radius
L_Virgo = 1e13 * L_sun            # ~1000 large galaxies

# Laniakea Supercluster (our supercluster)
R_Laniakea = 80 * Mpc             # radius
M_Laniakea = 1e17 * M_sun         # ~100,000 galaxies
v_bulk_Laniakea = 6.3e5           # m/s (630 km/s toward Great Attractor)
Great_Attractor_d = 75 * Mpc      # distance to Great Attractor

# Cosmic web
filament_spacing = 50 * Mpc       # typical void diameter
void_diameter = 30 * Mpc          # typical void
galaxy_cluster_sep = 25 * Mpc     # typical rich cluster separation

# =====================================================================
# OBSERVABLE UNIVERSE
# =====================================================================

R_observable = 46.5 * Gpc         # comoving radius
R_hubble = c / (67.4e3 / Mpc)     # Hubble radius (~14.5 Gpc)
t_universe = 13.8 * Gyr           # age
H_0 = 67.4e3 / Mpc                # Hubble constant in SI (1/s)

# CMB
T_CMB = 2.7255                    # K
u_CMB = 4 * sigma_SB * T_CMB**4 / c  # J/m^3 (radiation energy density)
L_CMB_total = u_CMB * c * 4 * np.pi * R_hubble**2  # CMB power through Hubble sphere

# Cosmic mass/energy budget
rho_crit = 3 * H_0**2 / (8 * np.pi * G)  # critical density
Omega_baryon = 0.049
Omega_dark_matter = 0.265
Omega_dark_energy = 0.686
Omega_radiation = 9.1e-5

rho_baryon = Omega_baryon * rho_crit
rho_total_matter = (Omega_baryon + Omega_dark_matter) * rho_crit

# Total baryon mass in observable universe
V_observable = (4/3) * np.pi * R_observable**3
M_baryon_universe = rho_baryon * V_observable
M_total_universe = rho_total_matter * V_observable

# Cosmic magnetic field (intergalactic, very uncertain)
B_cosmic_filament = 1e-11          # T (~10 nG in filaments, measured via Faraday rotation)
B_cosmic_void = 1e-15              # T (~1 fG in voids, lower limit from blazar observations)

# Total stars / galaxies
N_galaxies = 2e11                  # ~200 billion galaxies
N_stars = 1e22                     # ~10 sextillion stars


# =====================================================================
# C(r) operator
# =====================================================================

def Cr(r):
    return (1 + 2*r) * np.exp(-r/3) * np.exp(1j * np.pi * r / 4)

def Cr_mag(r):
    return abs(Cr(r))


# =====================================================================
# PART 1: COSMIC INVENTORY
# =====================================================================

def part1_cosmic_inventory():
    print("=" * 78)
    print("PART 1: COSMIC INVENTORY — measured quantities")
    print("=" * 78)

    # MW as single object
    print(f"\n  MILKY WAY AS ONE BODY:")
    print(f"    Total mass (virial):      {M_MW:.3e} kg ({M_MW/M_sun:.1e} M_sun)")
    print(f"    Baryonic mass:            {M_MW_baryonic:.3e} kg ({M_MW_baryonic/M_sun:.1e} M_sun)")
    print(f"    Luminosity:               {L_MW:.3e} W ({L_MW/L_sun:.1e} L_sun)")
    print(f"    Virial radius:            {R_MW_virial/kpc:.0f} kpc")
    print(f"    Disk radius:              {R_MW_disk/kpc:.0f} kpc")
    print(f"    B-field (local):          {B_MW:.1e} T")
    print(f"    Spin ang. momentum:       {L_MW_spin:.3e} kg m^2/s")

    # Satellite galaxies
    print(f"\n  MW SATELLITE GALAXIES:")
    print(f"  {'Name':16s}  {'Mass (M_sun)':>14s}  {'Distance':>12s}  {'v_orb (km/s)':>14s}")
    print(f"  {'-'*16}  {'-'*14}  {'-'*12}  {'-'*14}")
    total_sat_mass = 0
    total_sat_L = 0
    for name, (mass, dist) in sorted(mw_satellites.items(), key=lambda x: x[1][1]):
        v_orb = np.sqrt(G * M_MW / dist) if dist > 0 else 0
        L_orb = mass * v_orb * dist
        total_sat_mass += mass
        total_sat_L += L_orb
        print(f"  {name:16s}  {mass/M_sun:14.1e}  {dist/kpc:10.0f} kpc  {v_orb/1e3:14.0f}")

    print(f"\n    Total satellite mass:     {total_sat_mass:.3e} kg ({total_sat_mass/M_sun:.1e} M_sun)")
    print(f"    MW/satellite mass ratio:  {M_MW/total_sat_mass:.0f}x")
    print(f"    Total orbital ang. mom:   {total_sat_L:.3e} kg m^2/s")
    print(f"    MW spin / sat orbital:    {L_MW_spin/total_sat_L:.2f}")

    # Local Group
    print(f"\n  LOCAL GROUP (MW's neighborhood):")
    print(f"  {'Name':18s}  {'Mass (M_sun)':>14s}  {'Distance':>12s}")
    print(f"  {'-'*18}  {'-'*14}  {'-'*12}")
    total_lg_mass = 0
    for name, (mass, dist) in sorted(local_group.items(), key=lambda x: x[1][1]):
        total_lg_mass += mass
        d_str = f"{dist/kpc:.0f} kpc" if dist > 0 else "center"
        print(f"  {name:18s}  {mass/M_sun:14.1e}  {d_str:>12s}")
    print(f"\n    Total LG mass:            {M_local_group:.3e} kg ({M_local_group/M_sun:.1e} M_sun)")
    print(f"    LG radius:                {R_local_group/Mpc:.1f} Mpc")
    print(f"    MW fraction of LG mass:   {M_MW/M_local_group*100:.0f}%")

    # Superclusters
    print(f"\n  LARGER STRUCTURES:")
    print(f"    Virgo Cluster:            {M_Virgo/M_sun:.1e} M_sun at {d_Virgo/Mpc:.1f} Mpc")
    print(f"    Laniakea Supercluster:    {M_Laniakea/M_sun:.1e} M_sun, R ~ {R_Laniakea/Mpc:.0f} Mpc")
    print(f"    Great Attractor:          at {Great_Attractor_d/Mpc:.0f} Mpc, "
          f"bulk flow {v_bulk_Laniakea/1e3:.0f} km/s")

    # Observable universe
    print(f"\n  OBSERVABLE UNIVERSE:")
    print(f"    Age:                      {t_universe/Gyr:.1f} Gyr")
    print(f"    Hubble constant:          {H_0*Mpc/1e3:.1f} km/s/Mpc")
    print(f"    Hubble radius:            {R_hubble/Gpc:.1f} Gpc")
    print(f"    Comoving radius:          {R_observable/Gpc:.1f} Gpc")
    print(f"    CMB temperature:          {T_CMB:.4f} K")
    print(f"    Total baryonic mass:      {M_baryon_universe:.3e} kg ({M_baryon_universe/M_sun:.1e} M_sun)")
    print(f"    Total matter mass:        {M_total_universe:.3e} kg ({M_total_universe/M_sun:.1e} M_sun)")
    print(f"    Number of galaxies:       ~{N_galaxies:.0e}")
    print(f"    Number of stars:          ~{N_stars:.0e}")
    print(f"    Critical density:         {rho_crit:.3e} kg/m^3")
    print(f"    Baryon fraction:          {Omega_baryon*100:.1f}%")
    print(f"    Dark matter fraction:     {Omega_dark_matter*100:.1f}%")
    print(f"    Dark energy fraction:     {Omega_dark_energy*100:.1f}%")


# =====================================================================
# PART 2: EM vs GRAVITATIONAL ENERGY — cosmic scale
# =====================================================================

def part2_em_vs_gravity():
    print()
    print("=" * 78)
    print("PART 2: EM vs GRAVITATIONAL ENERGY — cosmic scale")
    print("=" * 78)

    # Local Group binding
    E_grav_LG = G * M_MW * (M_local_group - M_MW) / d_M31  # MW-M31 dominates
    print(f"\n  LOCAL GROUP BINDING:")
    print(f"    E_grav (MW-M31):          {E_grav_LG:.3e} J")

    # EM from MW + M31 over universe age
    E_em_LG = L_local_group * t_universe
    print(f"    E_em (LG, 13.8 Gyr):     {E_em_LG:.3e} J")
    print(f"    E_em / E_grav:            {E_em_LG/E_grav_LG:.1f}")

    # Virgo cluster
    E_grav_Virgo = 3 * G * M_Virgo**2 / (5 * R_Virgo)
    E_em_Virgo = L_Virgo * t_universe
    print(f"\n  VIRGO CLUSTER:")
    print(f"    E_grav (self-binding):    {E_grav_Virgo:.3e} J")
    print(f"    E_em (13.8 Gyr):          {E_em_Virgo:.3e} J")
    print(f"    E_em / E_grav:            {E_em_Virgo/E_grav_Virgo:.4f}")

    # CMB energy density vs gravitational energy density
    u_grav = rho_total_matter * c**2 * Omega_baryon  # gravitational mass-energy
    print(f"\n  COSMIC ENERGY DENSITIES:")
    print(f"    CMB radiation:            {u_CMB:.3e} J/m^3")
    print(f"    Baryon mass-energy:       {rho_baryon * c**2:.3e} J/m^3")
    print(f"    CMB / baryon:             {u_CMB / (rho_baryon * c**2):.3e}")
    print(f"    (CMB is {u_CMB / (rho_baryon * c**2) * 100:.4f}% of baryon rest energy)")

    # Cosmic magnetic field energy
    V_fil = 0.05 * V_observable    # filaments ~ 5% of volume
    V_void = 0.80 * V_observable   # voids ~ 80% of volume
    E_B_fil = (B_cosmic_filament**2 / (2*mu_0)) * V_fil
    E_B_void = (B_cosmic_void**2 / (2*mu_0)) * V_void
    E_B_total = E_B_fil + E_B_void
    E_grav_obs = G * M_total_universe**2 / R_observable  # rough binding
    print(f"\n  COSMIC MAGNETIC ENERGY:")
    print(f"    In filaments:             {E_B_fil:.3e} J")
    print(f"    In voids:                 {E_B_void:.3e} J")
    print(f"    Total:                    {E_B_total:.3e} J")
    print(f"    vs cosmic grav binding:   {E_B_total/E_grav_obs:.3e}")

    # Scale ladder
    solar_ratio = (L_sun * 4.6*Gyr) / (3*G*M_sun**2/(5*6.957e8))
    mw_ratio = (L_MW * 10*Gyr) / (3*G*M_MW_baryonic**2/(5*R_MW_disk))
    lg_ratio = E_em_LG / E_grav_LG
    virgo_ratio = E_em_Virgo / E_grav_Virgo

    print(f"\n  SCALE LADDER — E_em / E_grav:")
    print(f"    Sun (4.6 Gyr):            {solar_ratio:.1f}")
    print(f"    Milky Way (10 Gyr):       {mw_ratio:.1f}")
    print(f"    Local Group (13.8 Gyr):   {lg_ratio:.1f}")
    print(f"    Virgo (13.8 Gyr):         {virgo_ratio:.4f}")
    print(f"    Pattern: ratio GROWS at smaller scales (EM dominates more)")
    print(f"    At solar scale, EM has already radiated ~244x the binding energy")


# =====================================================================
# PART 3: C(r) AT COSMIC DISTANCES
# =====================================================================

def part3_Cr_cosmic():
    print()
    print("=" * 78)
    print("PART 3: C(r) AT COSMIC DISTANCES")
    print("=" * 78)

    print(f"\n  SCALE RECAP — r_opt and structural boundaries:")
    print(f"    Solar (r in AU):    r_opt=2.5 AU  = asteroid belt")
    print(f"    Galactic (r in kpc): r_opt=2.5 kpc = bar end")
    print(f"    What about Mpc scale?")

    # If r in Mpc
    print(f"\n  IF r IN Mpc:")
    print(f"  {'r (Mpc)':>10s}  {'|C(r)|':>12s}  {'what':>40s}")
    print(f"  {'-'*10}  {'-'*12}  {'-'*40}")

    cosmic_landmarks = [
        (0.05,  "MW virial radius (200 kpc)"),
        (0.78,  "Andromeda (M31)"),
        (1.5,   "Local Group radius"),
        (2.5,   "r_opt"),
        (3.5,   "Maffei / IC 342 group"),
        (5.0,   "Centaurus A group"),
        (8.0,   "full phase (2pi)"),
        (10.0,  "Leo cluster"),
        (16.5,  "Virgo cluster"),
        (20.0,  "Fornax cluster"),
        (25.0,  "dead zone (C < 0.1%)"),
        (50.0,  "typical void diameter"),
        (75.0,  "Great Attractor"),
        (100.0, "Shapley Supercluster"),
    ]
    for r_mpc, label in cosmic_landmarks:
        print(f"  {r_mpc:10.1f}  {Cr_mag(r_mpc):12.6f}  {label:>40s}")

    print(f"\n  AT Mpc SCALE:")
    print(f"    r_opt = 2.5 Mpc -- just beyond the Local Group edge")
    print(f"    This is where the NEAREST galaxy groups live")
    print(f"    (Maffei, Sculptor, IC 342 groups at 2-4 Mpc)")
    print(f"    r_opt marks the boundary between Local Group and neighbors")

    print(f"\n  FULL PHASE (2pi) at r = 8 Mpc:")
    print(f"    ~halfway to Virgo cluster")
    print(f"    This is the scale of the LOCAL SHEET")
    print(f"    (the flat plane of galaxies the MW sits in)")

    print(f"\n  DEAD ZONE (r ~ 25) at 25 Mpc:")
    print(f"    Virgo cluster is at 16.5 Mpc (inside C(r) range)")
    print(f"    Dead zone coincides with the edge of the Virgo Supercluster")
    print(f"    Beyond this: other superclusters, Hubble flow dominates")

    # Three-scale comparison
    print(f"\n  THREE-SCALE r_opt PATTERN:")
    print(f"    {'Scale':12s}  {'r_opt':>12s}  {'boundary':>35s}")
    print(f"    {'-'*12}  {'-'*12}  {'-'*35}")
    print(f"    {'Solar':12s}  {'2.5 AU':>12s}  {'asteroid belt (rocky/gas transition)':>35s}")
    print(f"    {'Galactic':12s}  {'2.5 kpc':>12s}  {'bar end (bar/spiral transition)':>35s}")
    print(f"    {'Cosmic':12s}  {'2.5 Mpc':>12s}  {'LG edge (bound/unbound transition)':>35s}")
    print(f"    ALL THREE: r_opt marks where the structure changes character")


# =====================================================================
# PART 4: THE QUARTER TURN — cosmic scale
# =====================================================================

def part4_quarter_turn():
    print()
    print("=" * 78)
    print("PART 4: THE QUARTER TURN — pi/4 at cosmic scale")
    print("=" * 78)

    # Does the MW orbit anything?
    # Yes — it falls toward the Great Attractor / Virgo
    print(f"\n  MW'S MOTION IN THE COSMOS:")
    print(f"    Peculiar velocity:        {v_bulk_Laniakea/1e3:.0f} km/s toward Great Attractor")
    print(f"    Distance to GA:           {Great_Attractor_d/Mpc:.0f} Mpc")
    print(f"    Crossing time:            {Great_Attractor_d/v_bulk_Laniakea/Gyr:.1f} Gyr")

    # The Hubble flow as "rotation"
    # At distance r from us, v_Hubble = H_0 * r
    # This is linear, not orbital — but it has an angular analog
    print(f"\n  HUBBLE FLOW AS 'ROTATION':")
    print(f"    H_0 = {H_0*Mpc/1e3:.1f} km/s/Mpc = {H_0:.3e} s^-1")
    print(f"    Hubble time: {1/H_0/Gyr:.1f} Gyr")
    print(f"    Hubble radius: {R_hubble/Gpc:.1f} Gpc")
    print(f"    At Hubble radius: v = c (everything beyond recedes at > c)")

    # Where does peculiar velocity = Hubble flow?
    # v_pec = H_0 * r → r = v_pec / H_0
    r_transition = v_bulk_Laniakea / H_0
    print(f"\n  TRANSITION: peculiar velocity = Hubble flow:")
    print(f"    r = v_pec / H_0 = {r_transition/Mpc:.1f} Mpc")
    print(f"    Inside this: gravity/EM dominates (bound structures)")
    print(f"    Outside this: Hubble expansion dominates (unbound)")
    print(f"    This is the cosmic equivalent of the corotation radius")

    # Compare to C(r) dead zone
    print(f"\n  COMPARISON TO C(r):")
    print(f"    C(r) dead zone at r ~ 25 Mpc")
    print(f"    Peculiar/Hubble transition at r ~ {r_transition/Mpc:.0f} Mpc")
    if abs(r_transition/Mpc - 25) < 10:
        print(f"    >>> NEAR MATCH: C(r) dies where expansion takes over <<<")

    # MW-M31 as a binary system
    print(f"\n  MW-M31 BINARY DYNAMICS:")
    print(f"    Separation:               {d_M31/kpc:.0f} kpc ({d_M31/Mpc:.2f} Mpc)")
    print(f"    Approach velocity:         {v_M31_approach/1e3:.0f} km/s")
    print(f"    Merger in:                ~{t_merger/Gyr:.1f} Gyr")
    print(f"    Orbital period (if bound): ~{2*np.pi*d_M31/v_M31_approach/Gyr:.0f} Gyr")
    P_binary = 2 * np.pi * d_M31 / v_M31_approach
    print(f"    Quarter turn:             ~{P_binary/Gyr/4:.0f} Gyr")
    print(f"    pi/4 turn:                ~{P_binary/Gyr/8:.0f} Gyr")
    print(f"    Universe age / binary P:  {t_universe/P_binary:.2f}")

    # Three-scale quarter turn comparison
    print(f"\n  THREE-SCALE PHASE TRANSITION:")
    print(f"    {'Scale':12s}  {'pi/4 or corotation':>30s}  {'observer ratio':>16s}")
    print(f"    {'-'*12}  {'-'*30}  {'-'*16}")
    print(f"    {'Solar':12s}  {'Parker spiral pi/4 at 1.04 AU':>30s}  {'Earth/pi4 = 1.04':>16s}")
    corot_gal = 7.9
    sun_gal = 8.2
    print(f"    {'Galactic':12s}  {'Corotation at {:.1f} kpc'.format(corot_gal):>30s}"
          f"  {'Sun/corot = {:.2f}'.format(sun_gal/corot_gal):>16s}")
    print(f"    {'Cosmic':12s}  {'Hubble transition ~{:.0f} Mpc'.format(r_transition/Mpc):>30s}"
          f"  {'(expansion wins)':>16s}")


# =====================================================================
# PART 5: ANGULAR MOMENTUM — cosmic scale
# =====================================================================

def part5_spin():
    print()
    print("=" * 78)
    print("PART 5: ANGULAR MOMENTUM — does the universe spin?")
    print("=" * 78)

    # Local Group angular momentum
    L_MW_M31 = M_MW * v_M31_approach * d_M31 * 0.5  # transverse component unknown
    print(f"\n  LOCAL GROUP ANGULAR MOMENTUM:")
    print(f"    MW-M31 (radial only):     {L_MW_M31:.3e} kg m^2/s")
    print(f"    MW spin:                  {L_MW_spin:.3e} kg m^2/s")
    print(f"    Ratio orbital/spin:       {L_MW_M31/L_MW_spin:.1f}x")

    # Satellite orbital angular momentum
    total_sat_L = 0
    for name, (mass, dist) in mw_satellites.items():
        v_orb = np.sqrt(G * M_MW / dist)
        total_sat_L += mass * v_orb * dist

    print(f"\n  SATELLITE ANGULAR MOMENTUM:")
    print(f"    Total satellite orbital:  {total_sat_L:.3e} kg m^2/s")
    print(f"    MW disk spin:             {L_MW_spin:.3e} kg m^2/s")
    print(f"    Ratio sat/disk:           {total_sat_L/L_MW_spin:.2f}")

    # Does the universe have net angular momentum?
    print(f"\n  COSMIC ANGULAR MOMENTUM:")
    print(f"    CMB shows no net rotation (< 10^-9 rad anisotropy)")
    print(f"    BUT: individual galaxies and clusters spin")
    print(f"    Galaxy spins are NOT random — cosmic web filaments")
    print(f"    show alignment of spin axes over ~10 Mpc scales")
    print(f"    (Observed: Tempel & Libeskind 2013, others)")

    # EM angular momentum
    L_dot_em_MW = L_MW / omega_MW  # photon angular momentum flux
    print(f"\n  EM ANGULAR MOMENTUM FROM MW:")
    print(f"    L_dot = L_MW / omega = {L_dot_em_MW:.3e} kg m^2/s^2")
    print(f"    Over 13.8 Gyr: {L_dot_em_MW * t_universe:.3e} kg m^2/s")
    print(f"    vs MW spin L:  {L_MW_spin:.3e}")
    print(f"    Ratio:         {L_dot_em_MW * t_universe / L_MW_spin:.1e}")

    # Scale ladder for angular momentum ratios
    print(f"\n  SCALE LADDER — orbital/spin angular momentum:")
    # Solar system: planets carry 99.7% of L
    solar_L_orb = 3.15e43  # total planetary orbital L (kg m^2/s)
    solar_L_spin = 1.1e42  # Sun's spin L
    print(f"    Solar:   L_orbital/L_spin = {solar_L_orb/solar_L_spin:.0f}x "
          f"(planets carry {solar_L_orb/(solar_L_orb+solar_L_spin)*100:.1f}%)")
    print(f"    MW:      L_satellite/L_disk = {total_sat_L/L_MW_spin:.2f} "
          f"(disk dominates)")
    print(f"    LG:      L_MW-M31/L_MW = {L_MW_M31/L_MW_spin:.0f}x")
    print(f"    Solar system: orbiters carry almost all angular momentum")
    print(f"    Galaxy: the disk itself carries the angular momentum")
    print(f"    Local Group: binary orbital L dominates again")
    print(f"    Pattern: alternating — orbiters, self, orbiters, self?")


# =====================================================================
# PART 6: THE BUBBLE — does Local Group touch Virgo?
# =====================================================================

def part6_bubble():
    print()
    print("=" * 78)
    print("PART 6: THE BUBBLE — Local Group to cosmic horizon")
    print("=" * 78)

    # Local Group zero-velocity surface
    # The radius where Hubble flow = gravitational pull
    r_zvs = (G * M_local_group / H_0**2)**(1/3)
    print(f"\n  LOCAL GROUP ZERO-VELOCITY SURFACE:")
    print(f"    (Where gravity balances expansion)")
    print(f"    r_zvs = (G*M_LG / H_0^2)^(1/3)")
    print(f"    r_zvs = {r_zvs/Mpc:.2f} Mpc")
    print(f"    LG nominal radius: {R_local_group/Mpc:.1f} Mpc")
    print(f"    r_zvs / R_LG: {r_zvs/R_local_group:.2f}")

    # Virgo infall
    v_Virgo_infall = 200e3  # m/s (our infall toward Virgo)
    print(f"\n  VIRGO CLUSTER:")
    print(f"    Distance:                 {d_Virgo/Mpc:.1f} Mpc")
    print(f"    Virial radius:            {R_Virgo/Mpc:.1f} Mpc")
    print(f"    Infall velocity:          {v_Virgo_infall/1e3:.0f} km/s")
    print(f"    LG inside Virgo virial?   {'YES' if d_Virgo < R_Virgo else 'NO'}")
    gap_virgo = d_Virgo - R_Virgo - r_zvs
    print(f"    LG zvs + Virgo virial:    {(r_zvs + R_Virgo)/Mpc:.1f} Mpc")
    print(f"    Separation:               {d_Virgo/Mpc:.1f} Mpc")
    if gap_virgo < 0:
        print(f"    >>> OVERLAP: {-gap_virgo/Mpc:.1f} Mpc <<<")
    else:
        print(f"    >>> GAP: {gap_virgo/Mpc:.1f} Mpc <<<")

    # Three-scale bubble comparison
    print(f"\n  THREE-SCALE BUBBLE COMPARISON:")
    print(f"    {'Scale':12s}  {'bubble radius':>16s}  {'neighbor dist':>16s}  {'ratio':>8s}  {'overlap?':>10s}")
    print(f"    {'-'*12}  {'-'*16}  {'-'*16}  {'-'*8}  {'-'*10}")

    # Solar
    r_hill_sun = 3.90  # ly
    d_alpha_cen = 4.37  # ly
    solar_ratio = r_hill_sun / d_alpha_cen
    print(f"    {'Solar':12s}  {'3.90 ly':>16s}  {'4.37 ly':>16s}  {solar_ratio:8.3f}  {'YES':>10s}")

    # Galactic (MW virial vs M31)
    gal_ratio = R_MW_virial / d_M31
    gal_overlap = 2*R_MW_virial > d_M31
    print(f"    {'Galactic':12s}  {'{:.0f} kpc'.format(R_MW_virial/kpc):>16s}"
          f"  {'{:.0f} kpc'.format(d_M31/kpc):>16s}"
          f"  {gal_ratio:8.3f}"
          f"  {'YES (CGM?)' if gal_overlap else 'MAYBE':>10s}")

    # Cosmic (LG zvs vs Virgo)
    cos_ratio = r_zvs / d_Virgo
    cos_overlap = r_zvs + R_Virgo > d_Virgo
    print(f"    {'Cosmic':12s}  {'{:.1f} Mpc'.format(r_zvs/Mpc):>16s}"
          f"  {'{:.1f} Mpc'.format(d_Virgo/Mpc):>16s}"
          f"  {cos_ratio:8.3f}"
          f"  {'YES' if cos_overlap else 'NO':>10s}")

    # Observable universe
    print(f"\n  COSMIC HORIZON:")
    print(f"    Hubble radius:            {R_hubble/Gpc:.1f} Gpc")
    print(f"    Observable radius:        {R_observable/Gpc:.1f} Gpc")
    print(f"    Ratio:                    {R_observable/R_hubble:.1f}")
    print(f"    Observable is {R_observable/R_hubble:.1f}x larger because the universe expanded")
    print(f"    while light was traveling toward us")

    # C(r) at cosmic scales
    print(f"\n  C(r) REACH:")
    print(f"    Dead zone at r ~ 25 units")
    print(f"    If unit = 1 Mpc: dead at 25 Mpc (Virgo cluster)")
    print(f"    If unit = 1 Gpc: dead at 25 Gpc (half the observable universe)")
    print(f"    If unit = Hubble radius: dead at 25 * {R_hubble/Gpc:.0f} Gpc = "
          f"{25*R_hubble/Gpc:.0f} Gpc")
    print(f"    What IS the right unit? The one where r_opt = structural boundary")


# =====================================================================
# PART 7: THE FOUNDING QUESTION — universal synthesis
# =====================================================================

def part7_founding_question():
    print()
    print("=" * 78)
    print("PART 7: IS GRAVITY A PRODUCT OF EM? — three-scale synthesis")
    print("=" * 78)

    r_zvs = (G * M_local_group / H_0**2)**(1/3)
    r_transition = v_bulk_Laniakea / H_0

    print(f"""
  WHAT THREE SCALES TELL US:

  1. r_opt = 2.5 MARKS A STRUCTURAL BOUNDARY AT EVERY SCALE.
     Solar:   2.5 AU  = asteroid belt   (rocky/gas boundary)
     Galaxy:  2.5 kpc = bar end         (bar/spiral boundary)
     Cosmic:  2.5 Mpc = LG edge        (bound/unbound boundary)
     EACH marks where the dominant structure changes character.
     This is not a coincidence of one number — it is a STRUCTURAL PRINCIPLE.
     Whatever r_opt is, it IS the transition point.

  2. THE OBSERVER SITS AT A PHASE RESONANCE.
     Earth:  1.04 AU  where Parker spiral = pi/4 (quarter turn)
     Sun:    8.2 kpc  at corotation (1.04x corotation radius)
     MW:     in the Local Sheet, near the Hubble transition (~{r_transition/Mpc:.0f} Mpc)
     At every scale, the observer is where two competing effects balance.

  3. THE BUBBLE ALWAYS REACHES TOWARD THE NEIGHBOR.
     Solar:   Hill sphere overlaps Alpha Centauri
     Galaxy:  virial halo stretches toward Andromeda
     Cosmic:  zero-velocity surface ({r_zvs/Mpc:.1f} Mpc) + Virgo virial
              ({'overlap' if r_zvs + 2.2*Mpc > 16.5*Mpc else 'near-touch'})
     Gravitational influence ALWAYS extends far enough to interact.

  4. DARK MATTER / DARK ENERGY AS EM COUPLING EFFECTS.
     Galaxy: flat rotation curves — "need" 25x invisible mass.
     Cosmos: accelerating expansion — "need" 68% dark energy.
     IF gravity is a product of EM, BOTH could be coupling artifacts:
       - Flat curves = EM coupling provides binding beyond baryonic
       - Acceleration = EM coupling weakens with scale (C(r) dies off)
     The EM/grav energy ratio DECREASES at larger scales:
       Sun: 244x, MW: 2451x, Virgo: 0.04x
     EM dominance inverts at cluster scale — precisely where
     dark energy becomes relevant.

  5. THE QUARTER TURN IS THE COUPLING ANGLE.
     pi/4 appears at every scale as a phase/geometry transition:
       - Parker spiral at 1 AU
       - Corotation at Sun's orbit
       - Magnetic pitch angle = 56% of pi/4 = 25 deg
     It is NOT an arbitrary parameter in C(r).
     It is the PHYSICAL angle where EM and mass effects balance.

  ====================================================================
  THE FOUNDING QUESTION: IS GRAVITY A PRODUCT OF ELECTROMAGNETISM?
  ====================================================================

  The data does not prove it. But:

  - C(r) is scale-free: the SAME structure (r_opt at transition,
    observer at phase balance, bubbles touching) repeats at AU,
    kpc, and Mpc scales.

  - If the decay rate (1/3) and phase rate (pi/4) are not arbitrary
    but emerge from EM field geometry (Parker spiral, synchrotron
    emission, dipole structure), then C(r) is not a mathematical
    accident but a description of how EM sources couple to mass.

  - The "dark" problems (matter and energy) both live at the scales
    where C(r) transitions from significant to dead.

  NEXT STEP: derive the decay rate 1/3 and phase rate pi/4 from
  measured EM field properties. If those constants come from
  the physics (not put in by hand), the case becomes quantitative.
""")


# =====================================================================
# MAIN
# =====================================================================

def main():
    part1_cosmic_inventory()
    part2_em_vs_gravity()
    part3_Cr_cosmic()
    part4_quarter_turn()
    part5_spin()
    part6_bubble()
    part7_founding_question()


if __name__ == "__main__":
    main()


# =====================================================================
# =====================================================================
# PART 2 — spherical completion (2026-12-08)
# =====================================================================
# Everything above this block is the flat-kernel snapshot, preserved
# byte-for-byte; its stdout prints first and unchanged. This block runs
# after main() and only appends output.
#
# Kernel [supplied]: C(rho) = lam (1+2rho) e^(-rho/3) e^(i pi rho/2), lam = 0.001
#   lam status open: an internal 2026-12-08 record lists it as unratified.
#   Phase law pi*rho/2 [supplied] replaces the retired flat pi*rho/4.
#   r_opt = 2.5 is a fixed input (peak of (1+2rho)e^(-rho/3)), not derived.
#   The 2.5 AU / kpc / Mpc pattern rests on chosen unit references.
# Labels: [derived] = computed here from stated inputs; [supplied] = given
# input; [asserted] = stated without derivation.
# =====================================================================

LAM_P2 = 0.001          # [supplied]; status open
K_FLAT = np.pi / 4      # retired flat phase rate (per unit rho)
K_SPH = np.pi / 2       # spherical phase rate (per unit rho) [supplied]


def C_p2(rho, k=K_SPH, lam=LAM_P2, decay=1/3, slope=2.0):
    """Kernel with explicit knobs so the eject test can remove each one."""
    rho = np.asarray(rho, dtype=float)
    return lam * (1 + slope*rho) * np.exp(-decay*rho) * np.exp(1j * k * rho)


def wrap_pi(x):
    return (x + np.pi) % (2*np.pi) - np.pi


def coherence_fraction(k, decay=1/3, slope=2.0):
    """|int_0^inf C drho| / int_0^inf |C| drho  (closed form; lam cancels).
    int (1+s rho) e^(-a rho) = 1/a + s/a^2, with a = decay - i k."""
    a = decay - 1j*k
    coh = 1/a + slope/a**2
    inc = 1/decay + slope/decay**2
    return abs(coh) / inc


def p2_ladder_ratios(G_=G, L_sun_=L_sun, M_sun_=M_sun, Gyr_=Gyr, kpc_=kpc,
                     Mpc_=Mpc):
    """Re-evaluate the flat E_em/E_grav scale ladder (no kernel inside)."""
    M_MW_b = 6e10 * M_sun_
    L_MW_ = 2.5e10 * L_sun_
    R_disk = 15 * kpc_
    M_LG = 5e12 * M_sun_
    M_MW_ = 1.5e12 * M_sun_
    L_LG = 5e10 * L_sun_
    t_u = 13.8 * Gyr_
    M_V = 1.2e15 * M_sun_
    R_V = 2.2 * Mpc_
    L_V = 1e13 * L_sun_
    R_sun_m = 6.957e8 * (kpc_ / kpc)        # carries the length rescale
    sun = (L_sun_ * 4.6*Gyr_) / (3*G_*M_sun_**2/(5*R_sun_m))
    mw = (L_MW_ * 10*Gyr_) / (3*G_*M_MW_b**2/(5*R_disk))
    lg = (L_LG * t_u) / (G_ * M_MW_ * (M_LG - M_MW_) / (780 * kpc_))
    vg = (L_V * t_u) / (3 * G_ * M_V**2 / (5 * R_V))
    return np.array([sun, mw, lg, vg])


P2_LANDMARKS = [
    (0.05,  "MW virial radius (200 kpc)"),
    (0.78,  "Andromeda (M31)"),
    (1.5,   "Local Group radius"),
    (2.5,   "r_opt"),
    (3.5,   "Maffei / IC 342 group"),
    (5.0,   "Centaurus A group"),
    (8.0,   "flat 'full phase (2pi)'"),
    (10.0,  "Leo cluster"),
    (16.5,  "Virgo cluster"),
    (20.0,  "Fornax cluster"),
    (25.0,  "dead zone"),
    (50.0,  "typical void diameter"),
    (75.0,  "Great Attractor"),
    (100.0, "Shapley Supercluster"),
]


def p2_peak_label(unit_in_Mpc=1.0, decay=1/3, slope=2.0):
    """Which flat landmark sits nearest the |C| peak when rho = r / unit."""
    r_mpc = np.array([r for r, _ in P2_LANDMARKS])
    rho = r_mpc / unit_in_Mpc
    mag = np.abs(C_p2(rho, decay=decay, slope=slope, lam=1.0))
    return P2_LANDMARKS[int(np.argmax(mag))][1], rho


def part2_spherical_completion():
    print()
    print("=" * 78)
    print("PART 2 — SPHERICAL COMPLETION (2026-12-08)")
    print("=" * 78)
    print("  Kernel [supplied]: C(rho) = lam(1+2rho)e^(-rho/3)e^(i*pi*rho/2), lam=0.001")
    print("  lam status: open (an internal 2026-12-08 record lists it as unratified)")
    print("  Flat snapshot above used e^(i*pi*r/4) and no lam; it is unchanged.")

    # --- 2.1 magnitudes do not move
    r = np.array([x for x, _ in P2_LANDMARKS])
    mag_flat = np.array([Cr_mag(x) for x in r])
    mag_sph_over_lam = np.abs(C_p2(r)) / LAM_P2
    dmax = np.max(np.abs(mag_flat - mag_sph_over_lam) / mag_flat)
    print(f"\n  2.1 |C| at the 14 Mpc landmarks: max relative change flat -> spherical "
          f"(lam divided out) = {dmax:.1e}  [derived]")
    print("      -> every |C(r)| printed in PART 3 is unchanged by the phase law.")
    print("      With lam=0.001 the absolute values are 1000x the snapshot's lam-free"
          " values (convention, not rate).  [derived]")

    # --- 2.2 phase-dependent quantities at the landmarks
    print("\n  2.2 PHASE-DEPENDENT QUANTITIES AT THE SAME LANDMARKS (rho = r/Mpc, chosen unit)")
    print(f"  {'r(Mpc)':>7s} {'phi_flat':>9s} {'phi_sph':>9s} {'turns_f':>8s} {'turns_s':>8s}"
          f" {'ReC/|C| f':>10s} {'ReC/|C| s':>10s}  what")
    for x, lab in P2_LANDMARKS:
        pf = wrap_pi(K_FLAT*x)
        ps = wrap_pi(K_SPH*x)
        print(f"  {x:7.2f} {pf:9.4f} {ps:9.4f} {x/8:8.3f} {x/4:8.3f}"
              f" {np.cos(K_FLAT*x):10.4f} {np.cos(K_SPH*x):10.4f}  {lab}")
    print("  (phi in rad wrapped to (-pi, pi]; turns = rho*k/(2pi))  [derived]")

    # --- 2.3 landmark positions move
    print("\n  2.3 PHASE LANDMARKS (rho, then Mpc under the chosen rho = r/Mpc map)  [derived]")
    for name, ang in [("lobe (pi/8)", np.pi/8), ("quarter turn (pi/2)", np.pi/2),
                      ("half turn (pi)", np.pi), ("full turn (2pi)", 2*np.pi)]:
        print(f"    {name:22s} flat rho = {ang/K_FLAT:5.2f}  ->  spherical rho = {ang/K_SPH:5.2f}")
    print("    Flat 'FULL PHASE (2pi) at r = 8 Mpc' -> spherical full turn at 4 Mpc,")
    print("    between the snapshot's Maffei/IC 342 (3.5) and Centaurus A (5.0) landmarks.")
    print("    At 8 Mpc the spherical phase is 4*pi (two full turns).")
    print(f"    Phase at r_opt=2.5: flat {K_FLAT*2.5/np.pi:.3f} pi -> spherical "
          f"{K_SPH*2.5/np.pi:.3f} pi; Re C/|C|: {np.cos(K_FLAT*2.5):.4f} -> {np.cos(K_SPH*2.5):.4f}")
    print("    The 'r_opt = 2.5 Mpc = LG edge' row is magnitude-only: unchanged.")

    # --- 2.4 coherent (interference) sum
    cf, cs = coherence_fraction(K_FLAT), coherence_fraction(K_SPH)
    print("\n  2.4 COHERENCE FRACTION |int C drho| / int |C| drho (closed form, lam cancels)")
    print(f"    flat pi/4: {cf:.6f}   spherical pi/2: {cs:.6f}  [derived]")

    # --- 2.5 EM vs gravity: no kernel, re-evaluated
    lad = p2_ladder_ratios()
    print("\n  2.5 E_em / E_grav LADDER (no C(r) inside) re-evaluated:  [derived]")
    print(f"    Sun {lad[0]:.1f}   MW {lad[1]:.1f}   LG {lad[2]:.1f}   Virgo {lad[3]:.4f}"
          "   -> identical to PART 2 above; the phase law cannot move them.")
    print("    Note: snapshot PART 7 prose says 'Virgo: 0.04x'; its own PART 2 computes"
          f" {lad[3]:.4f}. Pre-existing, not a phase-law effect.  [derived]")
    rt = v_bulk_Laniakea / H_0 / Mpc
    print(f"    Peculiar/Hubble transition {rt:.1f} Mpc = rho {rt:.2f}: flat phase "
          f"{rt/8:.3f} turns -> spherical {rt/4:.3f} turns  [derived]")

    # --- 2.6 eject-or-foundational test
    part2_eject_test()


def _same(a, b, tol=1e-9):
    a, b = np.atleast_1d(a).astype(float), np.atleast_1d(b).astype(float)
    return bool(np.all(np.abs(a - b) <= tol * np.maximum(np.abs(b), 1e-300)))


def part2_eject_test():
    print("\n  2.6 EJECT-OR-FOUNDATIONAL TEST (rule sealed before files were read)")
    print("    T1 = constant set to 1 with all other inputs left in SI (naive)")
    print("    T2 = constant set to 1 by a consistent change of units / map")
    print("    ejected (chosen reference): dimensionless outputs unchanged under T2")
    print("    foundational: a dimensionless output changes or cannot be formed")
    base_lad = p2_ladder_ratios()
    rows = []

    # G
    t1 = p2_ladder_ratios(G_=1.0)
    m_unit = 1.0 / G                                   # kg per new mass unit -> G'=1
    t2 = p2_ladder_ratios(G_=1.0, M_sun_=M_sun/m_unit, L_sun_=L_sun/m_unit)
    rows.append(("G", "E_em/E_grav ladder", _same(t1, base_lad), _same(t2, base_lad),
                 "ejected (chosen reference)" if _same(t2, base_lad) else "foundational",
                 f"T1 Sun ratio {t1[0]:.3e} vs {base_lad[0]:.1f}; T2 {t2[0]:.1f}"))

    # c (CMB/baryon ratio; u = 4 sigma T^4 / c, rho c^2)
    base_cb = (4*sigma_SB*T_CMB**4/c) / (Omega_baryon*(3*H_0**2/(8*np.pi*G))*c**2)
    t1_cb = (4*sigma_SB*T_CMB**4/1.0) / (Omega_baryon*(3*H_0**2/(8*np.pi*G))*1.0)
    s = c                                     # new time unit = 1/c s -> c'=1 (m per new unit)
    # rescale every input by its time dimension: sigma [M T^-3 K^-4] -> sigma/s^3,
    # G [L^3 M^-1 T^-2] -> G/s^2, H0 [T^-1] -> H0/s
    t2_cb = (4*(sigma_SB/s**3)*T_CMB**4/1.0) / (Omega_baryon*(3*(H_0/s)**2/(8*np.pi*(G/s**2)))*1.0)
    rows.append(("c", "CMB/baryon energy ratio", _same(t1_cb, base_cb), _same(t2_cb, base_cb),
                 "ejected (chosen reference)" if _same(t2_cb, base_cb) else "foundational",
                 f"base {base_cb:.4e}; T1 {t1_cb:.4e}; T2 {t2_cb:.4e}"))

    # H0 (transition radius in kernel units, rho_tr = v_pec / H0 / Mpc)
    base_tr = v_bulk_Laniakea / H_0 / Mpc
    t1_tr = v_bulk_Laniakea / 1.0 / Mpc
    s = 1.0 / H_0                              # new time unit = Hubble time -> H0'=1
    t2_tr = (v_bulk_Laniakea * s) / 1.0 / Mpc
    rows.append(("H0", "rho at peculiar/Hubble transition", _same(t1_tr, base_tr),
                 _same(t2_tr, base_tr),
                 "ejected (chosen reference)" if _same(t2_tr, base_tr) else "foundational",
                 f"base {base_tr:.3f}; T1 {t1_tr:.3e}; T2 {t2_tr:.3f}"))

    # Mpc as the rho unit (the 2.5-unit pattern)
    base_lab, _ = p2_peak_label(1.0)
    alt = {u: p2_peak_label(u)[0] for u in (0.3066, 0.5, 2.0, 3.0857e-22)}
    # 0.3066 Mpc = 1 Mly ; 3.0857e-22 Mpc = 1 m (T2 is impossible here: rho needs a unit)
    changed = any(v != base_lab for v in alt.values())
    rows.append(("Mpc (rho unit)", "landmark nearest abs-C peak", None, not changed,
                 "foundational" if changed else "ejected (chosen reference)",
                 "peak landmark: Mpc->" + base_lab + "; " +
                 "; ".join(f"unit {u} Mpc->{v}" for u, v in alt.items())))

    # lam (ratios / phases / coherence)
    r = np.array([x for x, _ in P2_LANDMARKS])
    base_rat = np.abs(C_p2(r)) / np.abs(C_p2(2.5))
    t1_rat = np.abs(C_p2(r, lam=1.0)) / np.abs(C_p2(2.5, lam=1.0))
    base_ph = np.angle(C_p2(r))
    t1_ph = np.angle(C_p2(r, lam=1.0))
    ok = _same(t1_rat, base_rat) and _same(t1_ph, base_ph)
    dead_abs = np.abs(C_p2(25.0))
    rows.append(("lam", "abs C / abs C(r_opt), phases, coherence", ok, ok,
                 "ejected (chosen reference)" if ok else "foundational",
                 f"ratios+phases identical with lam=1; absolute C(25) = {dead_abs:.3e} (lam=0.001)"
                 f" vs {np.abs(C_p2(25.0, lam=1.0)):.3e} (lam=1): any absolute threshold moves"))

    # decay 1/3 and slope 2 (these fix r_opt = 2.5): output = exact peak rho
    peak = lambda decay=1/3, slope=2.0: 1/decay - 1/slope   # d/drho (1+s rho)e^(-a rho) = 0
    lab_d, _ = p2_peak_label(1.0, decay=1.0)
    lab_s, _ = p2_peak_label(1.0, slope=1.0)
    rows.append(("decay 1/3", "peak rho (r_opt)", _same(peak(decay=1.0), peak()), None,
                 "foundational" if not _same(peak(decay=1.0), peak()) else "ejected (chosen reference)",
                 f"decay=1 -> peak rho {peak(decay=1.0):.2f} (was 2.50); nearest landmark {lab_d}"))
    rows.append(("slope 2", "peak rho (r_opt)", _same(peak(slope=1.0), peak()), None,
                 "foundational" if not _same(peak(slope=1.0), peak()) else "ejected (chosen reference)",
                 f"slope=1 -> peak rho {peak(slope=1.0):.2f} (was 2.50); nearest landmark {lab_s}"))

    # phase rate pi/2 -> 1 rad per rho
    cf1 = coherence_fraction(1.0)
    rows.append(("phase rate pi/2", "coherence fraction, full-turn rho", False, None,
                 "foundational",
                 f"coherence {coherence_fraction(K_SPH):.6f} -> {cf1:.6f}; full turn rho 4 -> {2*np.pi:.3f}"))

    for name, out, t1ok, t2ok, verdict, ev in rows:
        f = lambda v: "n/a" if v is None else ("unchanged" if v else "CHANGED")
        print(f"    EJECT|{name}|{out}|T1 {f(t1ok)}|T2 {f(t2ok)}|{verdict}|{ev}")
    print("    [derived] for every row above; verdict wording per the sealed rule.")
    print("    Reading the Mpc row: the 'r_opt = 2.5 Mpc = LG edge' match needs the")
    print("    human unit Mpc as the rho unit; with any other unit the peak lands on a")
    print("    different landmark. The scale choice is load-bearing for that pattern,")
    print("    so the pattern is unit-referenced, not geometric, until a geometric")
    print("    length unit is derived.  [derived]")
    print("    Reading the lam row: lam cancels from every ratio, phase and coherence")
    print("    value; it only sets absolute |C|, so absolute cut-offs such as a")
    print("    'C < 0.1%' dead-zone label depend on it.  [derived]")


if __name__ == "__main__":
    part2_spherical_completion()


# =====================================================================
# RECORD CONFLICTS — spherical completion Part 2 (2026-12-08)
# Source: box audit table egt_audit/cosmic_suite_spherical/out/record_conflicts.csv
# Appended after the Part 2 block; everything above is byte-for-byte unchanged.
# =====================================================================


def part2_record_conflicts():
    print()
    print("=" * 78)
    print("RECORD CONFLICTS — spherical completion Part 2 (2026-12-08)")
    print("  Numbers that move when the phase rate changes from pi*rho/4 (flat) to")
    print("  pi*rho/2 (spherical). flat -> spherical.  Source: record_conflicts.csv")
    print("=" * 78)
    print("  RC|PART 3 landmark 'full phase (2pi)'|r = 8 Mpc -> r = 4 Mpc|[derived]  (spherical phase at 8 Mpc = 4pi (two turns))")
    print("  RC|quarter / half / lobe landmarks (rho)|2 / 4 / 0.5 -> 1 / 2 / 0.25|[derived]  (rho = angle / rate)")
    print("  RC|phase at r_opt = 2.5|0.625 pi -> 1.250 pi|[derived]  (Re C/|C| -0.3827 -> -0.7071)")
    print("  RC|turns at peculiar/Hubble transition (9.35 Mpc)|1.168 -> 2.337|[derived]")
    print("  RC|coherence fraction |int C|/int|C||0.161048 -> 0.051946|[derived]  (new Part 2 quantity, not printed in flat)")
    print("  Quantities built only from |C| or |C|^2 do not move and are not listed.")


if __name__ == "__main__":
    part2_record_conflicts()


# =====================================================================
# PART 2 (continued) — side-by-side layer, (a) r_opt (b) E_em/E_grav
#                      (c) horizon condition (d) 402 count   (2026-12-09)
# =====================================================================
# Appended after the 2026-12-08 Part 2 / RECORD CONFLICTS blocks. Every
# line above this block (Part 1 flat snapshot, the 2026-12-08 Part 2 and
# its record conflicts) is byte-for-byte unchanged; this block only adds
# output after them.
#
# Sealed rules: sha256 2c3aa2b727dd0a4af98243daf6b0f9edeff2e3aa0c3e2ecb38a3f405c411ac2b
#   sealed 2026-12-09 05:14:27 EST, before any repo file was read.
#   (SEALED_RULES.md, short seal 2c3aa2b7)
#
# Kernel [supplied]: C(rho) = lam (1+2rho) e^(-rho/3) e^(i pi rho/2), lam = 0.001
#   Phase law pi*rho/2 [supplied]; flat pi*rho/4 is retired, kept as Part 1.
#   lam = 0.001 is ASSERTED per the 2026-12-09 regate (commit 4c1f9a4).
#     This replaces the label 'supplied; status open' used in the
#     2026-12-08 block above; that older text is left as written.
#   |C| = lam (1+2rho) e^(-rho/3) does not depend on the phase; the
#     magnitude peak rho = 1/(1/3) - 1/2 = 2.5 does not depend on it.
#     r = 2.5 was baked in as a chosen unit reference, not derived.
#   The 4*pi*rho^2 area and inverse-square are ASSERTED (4c1f9a4). The
#     Maxwell strip (141dabf, bbfd4ab, 0bab2d5) found no 1/r^2 law and no
#     c from the geometry. Any step below that uses c, H_0, G or a
#     Euclidean area carries those inputs as supplied/asserted.
#   402 count: 128*pi = 402.1239 is the supplied 'slice reading'. The
#     expression 402.3 = 128*pi - delta was retired in 4c1f9a4 and the
#     256*pi/8 path is quarantined there. No alpha, no 1/137 is used.
# Labels: [derived] = computed here from stated inputs; [supplied] = given
# input; [asserted] = stated without derivation from the two-rock axioms.
# =====================================================================

import io as _io_sbs
import re as _re_sbs
from contextlib import redirect_stdout as _redir_sbs


def _sbs_capture(fn):
    buf = _io_sbs.StringIO()
    with _redir_sbs(buf):
        fn()
    return buf.getvalue()


def _sbs_first(pattern, text, cast=float):
    m = _re_sbs.search(pattern, text)
    return cast(m.group(1)) if m else float("nan")


def _sbs_refine(f, lo, hi, n=200001):
    x = np.linspace(lo, hi, n)
    return x, f(x)


def _sbs_extrema(k, decay=1/3, slope=2.0, hi=60.0):
    """Phase-dependent optima of Re C (lam divided out) on rho in [0, hi]:
    first local max after 0, first local min, first zero, and the rho that
    maximises the partial coherent sum |int_0^rho C|."""
    x = np.linspace(0.0, hi, 1200001)
    re = (1 + slope*x) * np.exp(-decay*x) * np.cos(k*x)
    d = np.diff(re)
    sgn = np.sign(d)
    idx_max = np.where((sgn[:-1] > 0) & (sgn[1:] <= 0))[0]
    idx_min = np.where((sgn[:-1] < 0) & (sgn[1:] >= 0))[0]
    zero = x[np.where(np.diff(np.sign(re)) != 0)[0][0]]
    a = decay - 1j*k
    full = 1/a + slope/a**2
    F = full - np.exp(-a*x) * ((1 + slope*x)/a + slope/a**2)
    return dict(first_max=x[idx_max[0] + 1] if len(idx_max) else float("nan"),
                first_min=x[idx_min[0] + 1] if len(idx_min) else float("nan"),
                first_zero=zero,
                coh_peak=x[int(np.argmax(np.abs(F)))],
                coh_peak_val=float(np.max(np.abs(F))),
                mag_peak=x[int(np.argmax((1 + slope*x)*np.exp(-decay*x)))])


def part2_sidebyside():
    print()
    print("=" * 78)
    print("PART 2 (continued) — SIDE BY SIDE: FLAT pi*rho/4 (Part 1)  vs  SPHERICAL pi*rho/2")
    print("  sealed rules sha256 2c3aa2b7... (2026-12-09 05:14:27 EST)")
    print("=" * 78)
    print("  Kernel [supplied]: C(rho) = lam(1+2rho)e^(-rho/3)e^(i*pi*rho/2), lam = 0.001")
    print("  lam = 0.001: [asserted] per the 2026-12-09 regate (4c1f9a4); the 2026-12-08")
    print("    Part 2 text above says 'supplied; status open' - see record conflicts below.")
    print("  4*pi*rho^2 area and inverse-square: [asserted] (4c1f9a4). The Maxwell strip")
    print("    (141dabf/bbfd4ab/0bab2d5) found no 1/r^2 law and no c from the geometry.")
    print("  Part 1 columns come from the Part 1 code above (Cr(), part2_em_vs_gravity(),")
    print("  part6_bubble(), module constants); Part 2 columns are recomputed below.")
    rc = []                                    # record-conflict rows

    # ---------------------------------------------------------------- (a)
    print("\n  (a) r_opt AND PHASE-DEPENDENT OPTIMA   (rho, dimensionless)")
    print(f"  {'quantity':44s} {'Part 1 flat':>12s} {'Part 2 sph':>12s} {'delta':>10s}  label")
    fl, sp = _sbs_extrema(K_FLAT), _sbs_extrema(K_SPH)
    peak_f = 1/(1/3) - 1/2.0
    rows_a = [
        ("|C| magnitude peak, analytic 1/a - 1/s", peak_f, peak_f,
         "derived from supplied coefficients 2 and 1/3; CANNOT MOVE"),
        ("|C| magnitude peak, numeric argmax", fl["mag_peak"], sp["mag_peak"],
         "derived; CANNOT MOVE (|C| has no phase)"),
        ("Re C first zero (quarter turn, k*rho = pi/2)", fl["first_zero"], sp["first_zero"],
         "derived"),
        ("Re C first local max after rho=0", fl["first_max"], sp["first_max"], "derived"),
        ("Re C first local min (deepest negative lobe)", fl["first_min"], sp["first_min"],
         "derived"),
        ("argmax_rho |int_0^rho C| (coherent partial sum)", fl["coh_peak"], sp["coh_peak"],
         "derived"),
        ("phase at rho = 2.5 (in units of pi)", K_FLAT*2.5/np.pi, K_SPH*2.5/np.pi, "derived"),
        ("Re C / |C| at rho = 2.5", np.cos(K_FLAT*2.5), np.cos(K_SPH*2.5), "derived"),
    ]
    for name, f_, s_, lab in rows_a:
        print(f"  {name:44s} {f_:12.4f} {s_:12.4f} {s_-f_:+10.4f}  [{lab}]")
        if abs(s_ - f_) > 1e-6 and "CANNOT" not in lab:
            rc.append((f"(a) {name}", f"{f_:.4f} -> {s_:.4f}", "derived"))
    print("    Reading: the magnitude peak r_opt = 2.5 sits where it did; no phase law can move")
    print("    it. What moves are the phase-dependent landmarks: Re C changes sign at rho = 1")
    print("    (was 2). The 2.5 = 'Mpc / kpc / AU' reading rests on a chosen unit reference")
    print("    (r = 2.5 was baked in, not derived).  [asserted]")

    # ---------------------------------------------------------------- (b)
    t1 = _sbs_capture(part2_em_vs_gravity)
    fr = dict(
        sun=_sbs_first(r"Sun \(4\.6 Gyr\):\s+([\d.]+)", t1),
        mw=_sbs_first(r"Milky Way \(10 Gyr\):\s+([\d.]+)", t1),
        lg=_sbs_first(r"Local Group \(13\.8 Gyr\):\s+([\d.]+)", t1),
        virgo=_sbs_first(r"Virgo \(13\.8 Gyr\):\s+([\d.]+)", t1),
        cmb=_sbs_first(r"CMB / baryon:\s+([\d.eE+-]+)", t1),
    )
    lad = p2_ladder_ratios()
    cmb_full = (4*sigma_SB*T_CMB**4/c) / (Omega_baryon*(3*H_0**2/(8*np.pi*G))*c**2)
    # Part 1 prints these at fixed precision (.1f, .1f, .1f, .4f, .3e); Part 2 is
    # rounded to the same printed precision so the delta compares like with like.
    r1 = lambda v: float(f"{v:.1f}")
    cmb_p2 = float(f"{cmb_full:.3e}")
    print("\n  (b) E_em / E_grav ENERGY RATIOS   (dimensionless; measured SI inputs)")
    print("  (Part 1 prints 1 decimal / 4 decimals / 4 sig figs; Part 2 rounded to the same digits)")
    print(f"  {'quantity':44s} {'Part 1 flat':>12s} {'Part 2 sph':>12s} {'delta':>10s}  label")
    full_note = []
    for name, f_, s_full, s_ in [("Sun (4.6 Gyr)", fr["sun"], lad[0], r1(lad[0])),
                         ("Milky Way (10 Gyr)", fr["mw"], lad[1], r1(lad[1])),
                         ("Local Group (13.8 Gyr)", fr["lg"], lad[2], r1(lad[2])),
                         ("Virgo (13.8 Gyr)", fr["virgo"], lad[3], float(f"{lad[3]:.4f}"))]:
        print(f"  {name:44s} {f_:12.4f} {s_:12.4f} {s_-f_:+10.4f}  [derived; CANNOT MOVE]")
        full_note.append(f"{name} {s_full:.6g}")
        if abs(s_ - f_) > 1e-9:
            rc.append((f"(b) E_em/E_grav {name}", f"{f_:.4f} -> {s_:.4f}", "derived"))
    print(f"  {'CMB / baryon energy density':44s} {fr['cmb']:12.4e} {cmb_p2:12.4e} "
          f"{cmb_p2-fr['cmb']:+10.2e}  [derived; CANNOT MOVE]")
    if abs(cmb_p2 - fr['cmb']) > 1e-12:
        rc.append(("(b) CMB/baryon", f"{fr['cmb']:.4e} -> {cmb_p2:.4e}", "derived"))
    print("    Part 2 full precision: " + "; ".join(full_note) + f"; CMB/baryon {cmb_full:.6e}")
    print("    Reading: no C(r) enters any ratio (energies = measured luminosity x time over a")
    print("    binding energy 3GM^2/5R or G M1 M2/d). The phase law cannot move them; all four")
    print("    ratios and the CMB/baryon ratio are identical to the printed digits.  [derived]")
    print("    The binding energies use Newtonian G M^2/R; the inverse-square force law they")
    print("    stand on is [asserted] (4c1f9a4) and the geometry did not supply it.")
    print("    Only a kernel-weighted EM coupling could differ between parts; no such ratio")
    print("    exists in Part 1, so none is invented here.  [derived]")
    print(f"    Pre-existing: Part 1 PART 7 prose says 'Virgo: 0.04x'; its own PART 2 prints "
          f"{fr['virgo']:.4f}. Not a phase effect.  [derived]")

    # ---------------------------------------------------------------- (c)
    t6 = _sbs_capture(part6_bubble)
    t4 = _sbs_capture(part4_quarter_turn)
    h1 = dict(hub=_sbs_first(r"Hubble radius:\s+([\d.]+) Gpc", t6),
              obs=_sbs_first(r"Observable radius:\s+([\d.]+) Gpc", t6),
              zvs=_sbs_first(r"r_zvs = ([\d.]+) Mpc", t6),
              pec=_sbs_first(r"r = v_pec / H_0 = ([\d.]+) Mpc", t4))
    r_zvs_p2 = (G * M_local_group / H_0**2)**(1/3) / Mpc
    pec_p2 = v_bulk_Laniakea / H_0 / Mpc
    hub_p2 = c / H_0 / Gpc
    print("\n  (c) HORIZON CONDITION")
    print("  Part 1 horizon items: Hubble radius R_H = c/H_0 (recession v = c), observable")
    print("  radius, LG zero-velocity surface, peculiar/Hubble transition. None contains C.")
    print(f"  {'quantity':44s} {'Part 1 flat':>12s} {'Part 2 sph':>12s} {'delta':>10s}  label")
    for name, f_, s_, unit in [("Hubble radius c/H_0 (Gpc)", h1["hub"], round(hub_p2, 1), ""),
                               ("Observable radius (Gpc)", h1["obs"], R_observable/Gpc, ""),
                               ("LG zero-velocity surface (Mpc)", h1["zvs"], round(r_zvs_p2, 2), ""),
                               ("peculiar/Hubble transition (Mpc)", h1["pec"], round(pec_p2, 1), "")]:
        print(f"  {name:44s} {f_:12.2f} {s_:12.2f} {s_-f_:+10.2f}  [derived; CANNOT MOVE]")
        if abs(s_ - f_) > 1e-9:
            rc.append((f"(c) {name}", f"{f_:.2f} -> {s_:.2f}", "derived"))
    print("    Reading: R_H = c/H_0 takes c and H_0 as supplied SI inputs. The Maxwell strip got")
    print("    no c from the geometry, so this horizon is [supplied] by measurement, not by the")
    print("    kernel. The ZVS formula (G M / H_0^2)^(1/3) leans on Newtonian gravity [asserted].")
    print("  Kernel-side (phase) horizon: the radius where the phase closes a full turn, k*rho = 2*pi.")
    rho_close_f, rho_close_s = 2*np.pi/K_FLAT, 2*np.pi/K_SPH
    rho_H = R_hubble / Mpc                      # rho at R_H under the chosen map rho = r/Mpc
    print(f"  {'quantity':44s} {'Part 1 flat':>12s} {'Part 2 sph':>12s} {'delta':>10s}  label")
    rows_c = [("full-turn closure rho = 2*pi/k", rho_close_f, rho_close_s, "derived"),
              ("quarter-turn rho = (pi/2)/k", (np.pi/2)/K_FLAT, (np.pi/2)/K_SPH, "derived"),
              ("turns of phase at R_H (rho = r/Mpc chosen)", K_FLAT*rho_H/(2*np.pi),
               K_SPH*rho_H/(2*np.pi), "derived; map asserted"),
              ("turns of phase at ZVS (rho = r/Mpc chosen)", K_FLAT*r_zvs_p2/(2*np.pi),
               K_SPH*r_zvs_p2/(2*np.pi), "derived; map asserted")]
    for name, f_, s_, lab in rows_c:
        print(f"  {name:44s} {f_:12.4f} {s_:12.4f} {s_-f_:+10.4f}  [{lab}]")
        rc.append((f"(c) {name}", f"{f_:.4f} -> {s_:.4f}", lab))
    ratio_dead = abs(C_p2(25.0)) / abs(C_p2(2.5))
    print(f"    |C(25)| / |C(2.5)| = {ratio_dead:.6f} in both parts (magnitude only; 'dead zone'")
    print("    label is unchanged); with lam = 0.001 the absolute |C(25)| =",
          f"{abs(C_p2(25.0)):.3e} [derived; lam asserted].")
    print("    No Schwarzschild/horizon-radius expression r_s = 2GM/c^2 exists in Part 1; the")
    print("    Schwarzschild factor is [asserted] in the Two Rocks paper (4c1f9a4), so no")
    print("    kernel horizon radius is computed here.  [asserted]")

    # ---------------------------------------------------------------- (d)
    pi = np.pi
    s128 = 128*pi
    delta = s128 - 402.3
    flat_path = 256 * pi/8
    sph_path = 1024 * pi/8
    print("\n  (d) THE 402 COUNT")
    print("  Part 1 contains no 402 count (searched: no '402', '128' or 'pi/8' in Part 1 code).")
    print("  Flat-frame pairing path (256 pairings x pi/8) is the quarantined 402 path (4c1f9a4).")
    print(f"  {'quantity':44s} {'Part 1 flat':>12s} {'Part 2 sph':>12s} {'delta':>10s}  label")
    print(f"  {'pairings (32-step ring: 32x32 = 1024)':44s} {256:12d} {1024:12d} {1024-256:+10d}  "
          "[supplied (2026-12-08 record); 32x32 arithmetic derived; ring itself supplied]")
    print(f"  {'pairings x pi/8':44s} {flat_path:12.4f} {sph_path:12.4f} {sph_path-flat_path:+10.4f}  "
          "[derived arithmetic]")
    print(f"  {'128*pi (slice reading)':44s} {'n/a':>12s} {s128:12.4f} {'':>10s}  "
          "[supplied reading; 1024*pi/8 = 128*pi derived arithmetic]")
    print(f"  {'402.3 (supplied canon number)':44s} {'n/a':>12s} {402.3:12.4f} {'':>10s}  [supplied]")
    print(f"  {'delta = 128*pi - 402.3':44s} {'n/a':>12s} {delta:12.7f} {'':>10s}  "
          "[derived arithmetic; negative]")
    print(f"  {'relative gap |delta| / 402.3':44s} {'n/a':>12s} {abs(delta)/402.3:12.3e} {'':>10s}  [derived]")
    print("    Status: 402.3 = 128*pi - delta was RETIRED in 4c1f9a4; no geometric meaning of delta")
    print("    is derived (no finite-graph gap is computed anywhere). The 402 value used here is")
    print("    128*pi = 402.1239, the slice reading; 402.3 stays a supplied canon number with no")
    print("    derivation path.  The 256*pi/8 = 100.53 path is QUARANTINED (4c1f9a4, alongside")
    print("    the 2026-10-06 quarantine).  The multiplier 4 between 256 and 1024 pairings comes")
    print("    from the supplied 32-step ring, not from the two-rock axioms.  [supplied]")
    print(f"    Area cross-check (2026-12-08 record): 128*pi = 4*pi*32 (circumference x depth 1,")
    print(f"    {4*pi*32:.4f}); the sphere area 4*pi*rho^2 equals 128*pi only at rho = sqrt(32) = "
          f"{np.sqrt(32):.4f}.  4*pi*rho^2 is [asserted].")
    print("    No alpha / 1/137 is used or implied; X^2 - 137X + 402 = 0 is circular and is not")
    print("    a derivation.")
    rc.append(("(d) pairings", "256 -> 1024", "supplied (32-step ring)"))
    rc.append(("(d) pairings x pi/8", f"{flat_path:.4f} -> {sph_path:.4f}", "derived"))

    # --------------------------------------------------- label / provenance
    print("\n  RECORD CONFLICTS — numbers and labels that move, Part 1 flat -> Part 2 spherical")
    print("  (side-by-side layer, 2026-12-09)")
    for name, mv, lab in rc:
        print(f"  RC2|{name}|{mv}|[{lab}]")
    print("  RC2|label of lam = 0.001|'supplied; status open' (2026-12-08 Part 2 text) -> "
          "'asserted' (4c1f9a4)|[asserted]")
    print("  RC2|402 expression|'402.3 = 128*pi - delta' -> retired; 128*pi = 402.1239 slice reading|"
          "[supplied]")
    print("  RC2|area 4*pi*rho^2 / inverse-square|(used implicitly) -> labeled [asserted]|[asserted]")
    print("  Unchanged (cannot move; no phase in them): r_opt = 2.5, every |C| value, the four")
    print("  E_em/E_grav ratios, CMB/baryon, R_H, observable radius, ZVS, peculiar/Hubble transition.")
    print("  Pre-existing, left untouched in Part 1: the source comment on R_hubble says")
    print("  '~14.5 Gpc' while the code computes c/H_0 = "
          f"{R_hubble/Gpc:.2f} Gpc (14.5 is the Hubble time in Gyr).  [derived]")


if __name__ == "__main__":
    part2_sidebyside()
