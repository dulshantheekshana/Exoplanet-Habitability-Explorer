
import pandas as pd
import matplotlib.pyplot as plt

# Load NASA dataset
df = pd.read_csv("data/exoplanets.csv")

# Remove records without planetary radius
radius_data = df["pl_rade"].dropna()

# Compare planets with Earth
smaller = (radius_data < 1).sum()
larger = (radius_data > 1).sum()
equal = (radius_data == 1).sum()

total = len(radius_data)

print("EXOPLANET SIZE ANALYSIS")
print("-----------------------")

print("Planets with known radius:", total)

print(f"Smaller than Earth: {smaller}")
print(f"Larger than Earth: {larger}")
print(f"Equal to Earth: {equal}")

print("\nPERCENTAGES")

print(f"Smaller: {smaller / total * 100:.2f}%")
print(f"Larger: {larger / total * 100:.2f}%")

print("\nMEDIAN PLANETARY RADIUS:")
print(radius_data.median(), "Earth radii")

# Classify exoplanets by radius

earth_sized = (radius_data < 1.25).sum()

super_earth = (
    (radius_data >= 1.25) &
    (radius_data < 2)
).sum()

sub_neptune = (
    (radius_data >= 2) &
    (radius_data < 4)
).sum()

giant_planets = (radius_data >= 4).sum()

print("\nEXOPLANET CLASSIFICATION")
print("------------------------")

print("Earth-sized:", earth_sized)
print("Super-Earth:", super_earth)
print("Sub-Neptune:", sub_neptune)
print("Giant planets:", giant_planets)

# Create a histogram
# Focus on planets with radius up to 20 Earth radii
zoomed_data = radius_data[radius_data <= 20]

plt.figure(figsize=(10, 6))

plt.hist(zoomed_data, bins=40, edgecolor="black")

plt.xlabel("Planetary Radius (Earth radii)")
plt.ylabel("Number of Planets")
plt.title("Distribution of Exoplanet Radii (0–20 Earth Radii)")

plt.tight_layout()
plt.show()

# Planet classification pie chart

labels = [
    "Earth-sized",
    "Super-Earth",
    "Sub-Neptune",
    "Giant planets"
]

sizes = [
    earth_sized,
    super_earth,
    sub_neptune,
    giant_planets
]

plt.figure(figsize=(8, 8))

plt.pie(
    sizes,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Exoplanet Classification Distribution")

plt.tight_layout()
plt.show()

# Planetary density analysis

# Convert Jupiter masses into Earth masses
mass_earth = df["pl_bmassj"] * 317.83

# Calculate relative density
relative_density = mass_earth / (df["pl_rade"] ** 3)

# Remove missing and invalid values
density_data = relative_density[
    relative_density.notna() &
    (relative_density > 0) &
    (df["pl_rade"] > 0)
]

print("\nPLANETARY DENSITY ANALYSIS")
print("--------------------------")

print("Planets with valid density:", len(density_data))

print("Median relative density:",
      density_data.median())

print("Mean relative density:",
      density_data.mean())

# Density distribution investigation

print("\nDENSITY DISTRIBUTION")
print("--------------------")

print(density_data.describe())

# Find the 10 highest density values
# Investigate mass measurement quality

top_dense = df.loc[density_data.nlargest(10).index, [
    "pl_name",
    "pl_rade",
    "pl_bmassj",
    "pl_bmassprov",
    "pl_bmassjerr1",
    "pl_bmassjerr2",
    "pl_bmassjlim"
]].copy()

top_dense["relative_density"] = density_data.nlargest(10)

print("\nTOP 10 DENSITY OUTLIERS")
print(top_dense.to_string(index=False))

print("\nMASS MEASUREMENT QUALITY")
print("------------------------")

print("\nMass provenance:")
print(df["pl_bmassprov"].value_counts(dropna=False))

print("\nMass limit flags:")
print(df["pl_bmassjlim"].value_counts(dropna=False))

print("\nRecords with mass uncertainty:")
print(df["pl_bmassjerr1"].notna().sum())

print("\nRecords without mass uncertainty:")
print(df["pl_bmassjerr1"].isna().sum())



# Filter for more reliable density analysis

reliable_mask = (
    (df["pl_bmassprov"] == "Mass") &
    (df["pl_bmassjlim"] == 0) &
    (df["pl_rade"] > 0) &
    (df["pl_bmassj"] > 0)
)

reliable_data = df.loc[reliable_mask].copy()

reliable_data["relative_density"] = (
    reliable_data["pl_bmassj"] * 317.83 /
    reliable_data["pl_rade"] ** 3
)

print("\nRELIABLE DENSITY DATA")
print("Records:", len(reliable_data))
print("Median relative density:",
      reliable_data["relative_density"].median())
print("Mean relative density:",
      reliable_data["relative_density"].mean())

print("\nTOP 10 DENSITY VALUES")
print(
    reliable_data.nlargest(10, "relative_density")[
        ["pl_name", "pl_rade", "pl_bmassj",
         "pl_bmassprov", "pl_bmassjlim", "relative_density"]
    ].to_string(index=False)
)



# Investigate the highest-density planet

planet = df[df["pl_name"] == "KOI-2513.01"]

print("\nKOI-2513.01 MEASUREMENT DETAILS")
print(planet[[
    "pl_name",
    "pl_rade",
    "pl_bmassj",
    "pl_bmassjerr1",
    "pl_bmassjerr2",
    "pl_bmassjlim",
    "pl_bmassprov"
]].to_string(index=False))

# Investigate radius and mass uncertainties

planet = df[df["pl_name"] == "KOI-2513.01"]

print("\nKOI-2513.01 UNCERTAINTY ANALYSIS")

print(planet[[
    "pl_name",
    "pl_rade",
    "pl_radeerr1",
    "pl_radeerr2",
    "pl_bmassj",
    "pl_bmassjerr1",
    "pl_bmassjerr2"
]].to_string(index=False))

# Radius uncertainty analysis

# Radius uncertainty analysis

radius_data = df[
    (df["pl_rade"] > 0) &
    df["pl_radeerr1"].notna() &
    df["pl_radeerr2"].notna()
].copy()

radius_data["relative_radius_uncertainty"] = (
    (radius_data["pl_radeerr1"].abs() +
     radius_data["pl_radeerr2"].abs()) / 2
) / radius_data["pl_rade"] * 100

print("\nRADIUS UNCERTAINTY ANALYSIS")
print("Records:", len(radius_data))

print("Median uncertainty (%):",
      radius_data["relative_radius_uncertainty"].median())

print("Mean uncertainty (%):",
      radius_data["relative_radius_uncertainty"].mean())

print("\nTOP 10 LARGEST RADIUS UNCERTAINTIES")

print(
    radius_data.nlargest(10, "relative_radius_uncertainty")[
        ["pl_name", "pl_rade",
         "pl_radeerr1", "pl_radeerr2",
         "relative_radius_uncertainty"]
    ].to_string(index=False)
)


# Create quality-controlled density dataset

quality_data = df[
    (df["pl_bmassprov"] == "Mass") &
    (df["pl_bmassjlim"] == 0) &
    (df["pl_rade"] > 0) &
    (df["pl_bmassj"] > 0) &
    (df["pl_radeerr1"].notna()) &
    (df["pl_radeerr2"].notna())
].copy()

quality_data["radius_uncertainty_pct"] = (
    (quality_data["pl_radeerr1"].abs() +
     quality_data["pl_radeerr2"].abs()) / 2
) / quality_data["pl_rade"] * 100

quality_data = quality_data[
    quality_data["radius_uncertainty_pct"] <= 20
]

quality_data["relative_density"] = (
    quality_data["pl_bmassj"] * 317.83 /
    quality_data["pl_rade"] ** 3
)

print("\nQUALITY-CONTROLLED DATASET")
print("Remaining planets:", len(quality_data))

print("Median relative density:",
      quality_data["relative_density"].median())

print("Mean relative density:",
      quality_data["relative_density"].mean())


print("\nTOP 10 LARGEST DENSITIES AFTER FILTERING")

print(
    quality_data.nlargest(10, "relative_density")[
        ["pl_name", "pl_rade", "pl_bmassj",
         "radius_uncertainty_pct", "relative_density"]
    ].to_string(index=False)
)

# Investigate mass uncertainties of density outliers

top_planets = quality_data.nlargest(10, "relative_density")

print("\nMASS UNCERTAINTY OF TOP 10 DENSITY OUTLIERS")

print(
    top_planets[[
        "pl_name",
        "pl_bmassj",
        "pl_bmassjerr1",
        "pl_bmassjerr2",
        "pl_bmassprov",
        "pl_bmassjlim"
    ]].to_string(index=False)
)


# Combined measurement uncertainty analysis

quality_data["mass_uncertainty_pct"] = (
    (quality_data["pl_bmassjerr1"].abs() +
     quality_data["pl_bmassjerr2"].abs()) / 2
) / quality_data["pl_bmassj"] * 100

print("\nCOMBINED UNCERTAINTY ANALYSIS")

print("Median mass uncertainty (%):",
      quality_data["mass_uncertainty_pct"].median())

print("Median radius uncertainty (%):",
      quality_data["radius_uncertainty_pct"].median())

print("Records with mass uncertainty:",
      quality_data["mass_uncertainty_pct"].notna().sum())


      # Estimate relative density uncertainty

quality_data["density_uncertainty_pct"] = (
    (
        quality_data["mass_uncertainty_pct"] ** 2 +
        (3 * quality_data["radius_uncertainty_pct"]) ** 2
    ) ** 0.5
)

print("\nDENSITY UNCERTAINTY ANALYSIS")

print("Records:",
      quality_data["density_uncertainty_pct"].notna().sum())

print("Median density uncertainty (%):",
      quality_data["density_uncertainty_pct"].median())

print("Mean density uncertainty (%):",
      quality_data["density_uncertainty_pct"].mean())

print("\nTOP 10 HIGHEST DENSITY UNCERTAINTIES")

print(
    quality_data.nlargest(10, "density_uncertainty_pct")[
        ["pl_name", "relative_density",
         "mass_uncertainty_pct",
         "radius_uncertainty_pct",
         "density_uncertainty_pct"]
    ].to_string(index=False)
)

# Classify density uncertainty

def classify_uncertainty(value):
    if pd.isna(value):
        return "Unavailable"
    elif value <= 20:
        return "Low (<=20%)"
    elif value <= 50:
        return "Moderate (20-50%)"
    else:
        return "High (>50%)"


quality_data["uncertainty_category"] = (
    quality_data["density_uncertainty_pct"]
    .apply(classify_uncertainty)
)

print("\nDENSITY UNCERTAINTY CATEGORIES")

print(
    quality_data["uncertainty_category"]
    .value_counts()
)


# ==========================================
# STAGE 5 - HABITABILITY ANALYSIS
# STEP 2 - STELLAR INSOLATION
# ==========================================

insolation_data = df["pl_insol"].dropna()

print("\nSTELLAR INSOLATION ANALYSIS")

print("Planets with known insolation:", len(insolation_data))

print("Median insolation:",
      insolation_data.median())

print("Mean insolation:",
      insolation_data.mean())

print("\nINSOLATION DISTRIBUTION")

print("Below Earth's insolation:",
      (insolation_data < 1).sum())

print("Approximately Earth-like (0.8–1.2):",
      ((insolation_data >= 0.8) &
       (insolation_data <= 1.2)).sum())

print("Above Earth's insolation:",
      (insolation_data > 1).sum())


# ==========================================
# STEP 3 - EARTH-LIKE INSOLATION CANDIDATES
# ==========================================

earth_like = df[
    (df["pl_insol"] >= 0.8) &
    (df["pl_insol"] <= 1.2)
].copy()

earth_like = earth_like.sort_values(
    by="pl_insol"
)

print("\nEARTH-LIKE INSOLATION CANDIDATES")

print("Total candidates:", len(earth_like))

print(
    earth_like[
        ["pl_name", "hostname", "pl_insol",
         "pl_eqt", "pl_orbsmax", "st_teff"]
    ].to_string(index=False)
)

earth_like.to_csv(
    "data/earth_like_insolation_candidates.csv",
    index=False
)


# ==========================================
# STEP 4 - POTENTIALLY ROCKY CANDIDATES
# ==========================================

candidate_data = earth_like[
    earth_like["pl_rade"].notna() &
    (earth_like["pl_rade"] > 0)
].copy()

rocky_candidates = candidate_data[
    candidate_data["pl_rade"] < 1.6
].copy()

print("\nPOTENTIALLY ROCKY CANDIDATES")

print("Total:", len(rocky_candidates))

print(
    rocky_candidates[
        ["pl_name", "pl_rade", "pl_insol",
         "pl_eqt", "pl_bmassprov"]
    ].sort_values("pl_rade").to_string(index=False)
)



# ==========================================
# STEP 5 - CANDIDATE DATA QUALITY
# ==========================================

print("\nCANDIDATE DATA QUALITY")

columns = [
    "pl_name",
    "pl_rade",
    "pl_radeerr1",
    "pl_radeerr2",
    "pl_bmassj",
    "pl_bmassprov",
    "pl_bmassjerr1",
    "pl_bmassjerr2",
    "pl_bmassjlim"
]

print(
    rocky_candidates[columns].to_string(index=False)
)


# ==========================================
# STEP 6 - CANDIDATE DENSITY ANALYSIS
# ==========================================

candidate_data = rocky_candidates.copy()

candidate_data["mass_earth"] = (
    candidate_data["pl_bmassj"] * 317.83
)

candidate_data["relative_density"] = (
    candidate_data["mass_earth"] /
    candidate_data["pl_rade"] ** 3
)

print("\nCANDIDATE RELATIVE DENSITIES")

print(
    candidate_data[
        ["pl_name", "mass_earth",
         "pl_rade", "relative_density",
         "pl_bmassprov"]
    ].sort_values(
        "relative_density",
        ascending=False
    ).to_string(index=False)
)


# ==========================================
# STEP 7 - DENSITY UNCERTAINTY
# ==========================================

candidate_data["mass_uncertainty_pct"] = (
    (
        candidate_data["pl_bmassjerr1"].abs() +
        candidate_data["pl_bmassjerr2"].abs()
    ) / 2
) / candidate_data["pl_bmassj"] * 100

candidate_data["radius_uncertainty_pct"] = (
    (
        candidate_data["pl_radeerr1"].abs() +
        candidate_data["pl_radeerr2"].abs()
    ) / 2
) / candidate_data["pl_rade"] * 100

candidate_data["density_uncertainty_pct"] = (
    (
        candidate_data["mass_uncertainty_pct"] ** 2 +
        (3 * candidate_data["radius_uncertainty_pct"]) ** 2
    ) ** 0.5
)

print("\nDENSITY UNCERTAINTY ANALYSIS")

print(
    candidate_data[
        ["pl_name", "mass_uncertainty_pct",
         "radius_uncertainty_pct",
         "density_uncertainty_pct"]
    ].to_string(index=False)
)



# ==========================================
# STEP 8 - HIGHER-CONFIDENCE DATA SUBSET
# ==========================================

reliable_candidates = candidate_data[
    (candidate_data["pl_bmassprov"] == "Mass") &
    (candidate_data["pl_bmassjlim"] == 0) &
    (candidate_data["pl_bmassjerr1"].notna()) &
    (candidate_data["pl_bmassjerr2"].notna()) &
    (candidate_data["pl_radeerr1"].notna()) &
    (candidate_data["pl_radeerr2"].notna())
].copy()

print("\nCANDIDATES WITH COMPLETE MEASUREMENTS")

print("Total:", len(reliable_candidates))

print(
    reliable_candidates[
        ["pl_name", "pl_rade", "pl_bmassj",
         "relative_density", "density_uncertainty_pct"]
    ].to_string(index=False)
)



# ==========================================
# STEP 9 - KOPPARAPU HABITABLE ZONE MODEL
# ==========================================

def calculate_hz_boundaries(teff):

    # Model validity range
    if pd.isna(teff) or not (2600 <= teff <= 7200):
        return pd.Series([float("nan"), float("nan")])

    T = teff - 5780

    # Inner boundary: Runaway Greenhouse
    inner = (
        1.107
        + 1.332e-4 * T
        + 1.580e-8 * T**2
        - 8.308e-12 * T**3
        - 1.931e-15 * T**4
    )

    # Outer boundary: Maximum Greenhouse
    outer = (
        0.356
        + 6.171e-5 * T
        + 1.698e-9 * T**2
        - 3.198e-12 * T**3
        - 5.575e-16 * T**4
    )

    return pd.Series([inner, outer])


candidate_data[
    ["hz_inner_flux", "hz_outer_flux"]
] = candidate_data["st_teff"].apply(
    calculate_hz_boundaries
)


def classify_hz(row):

    if pd.isna(row["hz_inner_flux"]):
        return "Outside model temperature range"

    if pd.isna(row["pl_insol"]):
        return "Insolation unavailable"

    if row["pl_insol"] > row["hz_inner_flux"]:
        return "Inside inner boundary"

    elif row["pl_insol"] < row["hz_outer_flux"]:
        return "Beyond outer boundary"

    else:
        return "Within conservative HZ"


candidate_data["hz_status"] = candidate_data.apply(
    classify_hz,
    axis=1
)

print("\nKOPPARAPU HABITABLE ZONE ANALYSIS")

print(
    candidate_data[
        ["pl_name", "st_teff", "pl_insol",
         "hz_inner_flux", "hz_outer_flux",
         "hz_status"]
    ].to_string(index=False)
)



# ==========================================
# STEP 10 - HABITABLE ZONE ANALYSIS (66)
# ==========================================

earth_like[
    ["hz_inner_flux", "hz_outer_flux"]
] = earth_like["st_teff"].apply(
    calculate_hz_boundaries
)

earth_like["hz_status"] = earth_like.apply(
    classify_hz,
    axis=1
)

print("\nHABITABLE ZONE RESULTS - ALL 66")

print("\nSTATUS DISTRIBUTION")

print(earth_like["hz_status"].value_counts())

print("\nPLANETS WITHIN CONSERVATIVE HZ")

hz_candidates = earth_like[
    earth_like["hz_status"] == "Within conservative HZ"
].copy()

print("Total:", len(hz_candidates))

print(
    hz_candidates[
        ["pl_name", "pl_rade", "pl_insol",
         "st_teff", "hz_inner_flux", "hz_outer_flux"]
    ].to_string(index=False)
)

hz_candidates.to_csv(
    "data/habitable_zone_candidates.csv",
    index=False
)



# ==========================================
# STEP 11 - ROCKY HZ CANDIDATES
# ==========================================

rocky_hz_candidates = earth_like[
    (earth_like["hz_status"] == "Within conservative HZ") &
    (earth_like["pl_rade"] > 0) &
    (earth_like["pl_rade"] < 1.6)
].copy()

print("\nPOTENTIALLY ROCKY HZ CANDIDATES")

print("Total:", len(rocky_hz_candidates))

print(
    rocky_hz_candidates[
        ["pl_name", "pl_rade", "pl_insol",
         "pl_eqt", "st_teff", "pl_bmassprov"]
    ].to_string(index=False)
)

rocky_hz_candidates.to_csv(
    "data/rocky_habitable_zone_candidates.csv",
    index=False
)



# ==========================================
# STEP 12 - HABITABLE ZONE DISTANCES
# ==========================================

final_candidates = rocky_hz_candidates.copy()

# Convert logarithmic stellar luminosity to solar units
final_candidates["luminosity_solar"] = (
    10 ** final_candidates["st_lum"]
)

# Calculate habitable-zone distances
final_candidates["hz_inner_au"] = (
    final_candidates["luminosity_solar"] /
    final_candidates["hz_inner_flux"]
) ** 0.5

final_candidates["hz_outer_au"] = (
    final_candidates["luminosity_solar"] /
    final_candidates["hz_outer_flux"]
) ** 0.5

print("\nHABITABLE ZONE DISTANCE ANALYSIS")

print(
    final_candidates[
        ["pl_name", "pl_orbsmax",
         "hz_inner_au", "hz_outer_au"]
    ].to_string(index=False)
)

# STEP 13 - INSOLATION VERIFICATION

final_candidates["calculated_insolation"] = (
    final_candidates["luminosity_solar"] /
    (final_candidates["pl_orbsmax"] ** 2)
)

final_candidates["insolation_difference"] = (
    final_candidates["calculated_insolation"] -
    final_candidates["pl_insol"]
)

print("\nINSOLATION VERIFICATION")

print(
    final_candidates[
        ["pl_name", "pl_insol",
         "calculated_insolation",
         "insolation_difference"]
    ].to_string(index=False)
)

import matplotlib.pyplot as plt

for _, row in final_candidates.iterrows():

    plt.figure(figsize=(8, 2))

    plt.axvspan(
        row["hz_inner_au"],
        row["hz_outer_au"],
        alpha=0.3,
        label="Habitable Zone"
    )

    plt.axvline(
        row["pl_orbsmax"],
        linestyle="--",
        label="Planet Orbit"
    )

    plt.title(f'{row["pl_name"]} - Habitable Zone')
    plt.xlabel("Orbital Distance (AU)")
    plt.yticks([])
    plt.legend()
    plt.grid(axis="x", alpha=0.3)

    plt.show()

    # STEP 15 - RELATIVE HZ POSITION

final_candidates["hz_position"] = (
    (final_candidates["pl_orbsmax"] -
     final_candidates["hz_inner_au"]) /
    (final_candidates["hz_outer_au"] -
     final_candidates["hz_inner_au"])
)

print("\nRELATIVE HABITABLE ZONE POSITION")

print(
    final_candidates[
        ["pl_name", "hz_position"]
    ].to_string(index=False)
)

# STEP 16 - INNER HZ FLUX MARGIN

final_candidates["inner_flux_margin"] = (
    (1 - final_candidates["pl_insol"] /
     final_candidates["hz_inner_flux"]) * 100
)

print("\nINNER HZ FLUX MARGIN")

print(
    final_candidates[
        ["pl_name", "pl_insol",
         "hz_inner_flux", "inner_flux_margin"]
    ].to_string(index=False)
)

# STEP 17 - OUTER HZ FLUX MARGIN

final_candidates["outer_flux_margin"] = (
    (final_candidates["pl_insol"] /
     final_candidates["hz_outer_flux"] - 1) * 100
)

print("\nOUTER HZ FLUX MARGIN")

print(
    final_candidates[
        ["pl_name", "pl_insol",
         "hz_outer_flux", "outer_flux_margin"]
    ].to_string(index=False)
)


# STEP 18 - FINAL HZ COMPARISON

comparison = final_candidates[
    ["pl_name", "pl_rade", "pl_insol",
     "hz_inner_au", "pl_orbsmax",
     "hz_outer_au", "hz_position",
     "inner_flux_margin", "outer_flux_margin"]
].copy()

comparison = comparison.round(4)

print("\nFINAL HABITABLE ZONE COMPARISON")
print(comparison.to_string(index=False))


# STEP 19 - HOST STAR ANALYSIS

star_analysis = final_candidates[
    ["pl_name", "hostname", "st_teff",
     "st_lum", "luminosity_solar", "sy_dist"]
].copy()

print("\nHOST STAR COMPARISON")
print(star_analysis.to_string(index=False))

import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Stellar temperatures
axes[0].bar(
    star_analysis["hostname"],
    star_analysis["st_teff"]
)
axes[0].set_title("Host Star Effective Temperature")
axes[0].set_ylabel("Temperature (K)")

# Stellar luminosities
axes[1].bar(
    star_analysis["hostname"],
    star_analysis["luminosity_solar"]
)
axes[1].set_title("Host Star Luminosity")
axes[1].set_ylabel("Luminosity (Solar Units)")

plt.tight_layout()
plt.show()

sun_temperature = 5778
sun_luminosity = 1.0

star_analysis["temperature_ratio"] = (
    star_analysis["st_teff"] / sun_temperature
)

star_analysis["luminosity_percentage"] = (
    star_analysis["luminosity_solar"] * 100
)

print(star_analysis[
    ["hostname", "temperature_ratio",
     "luminosity_percentage"]
].to_string(index=False))

# STEP 21 - WIEN'S DISPLACEMENT LAW

wien_constant = 2.898e-3

star_analysis["peak_wavelength_nm"] = (
    wien_constant / star_analysis["st_teff"]
) * 1e9

print("\nSTELLAR PEAK WAVELENGTH ANALYSIS")

print(
    star_analysis[
        ["hostname", "st_teff", "peak_wavelength_nm"]
    ].to_string(index=False)
)

sun_temp = 5778

sun_peak_nm = (2.898e-3 / sun_temp) * 1e9

star_analysis["sun_peak_nm"] = sun_peak_nm

star_analysis["peak_shift_percentage"] = (
    (star_analysis["peak_wavelength_nm"] /
     sun_peak_nm - 1) * 100
)

print("SUN PEAK WAVELENGTH:", sun_peak_nm, "nm")

print(
    star_analysis[
        ["hostname", "peak_wavelength_nm",
         "peak_shift_percentage"]
    ].to_string(index=False)
)

# STEP 23 - CHECK AVAILABLE STELLAR DATA

print("\nAVAILABLE STELLAR PARAMETERS")

print(df.columns.tolist())

# STEP 24 - ORBITAL PERIOD ANALYSIS

print("\nPLANETARY ORBITAL PERIODS")

print(
    final_candidates[
        ["pl_name", "hostname", "pl_orbper"]
    ].to_string(index=False)
)


# STEP 25 - ORBITAL FREQUENCY

final_candidates["orbital_frequency_hz"] = (
    1 / (final_candidates["pl_orbper"] * 86400)
)

print("\nORBITAL FREQUENCY ANALYSIS")

print(
    final_candidates[
        ["pl_name", "pl_orbper",
         "orbital_frequency_hz"]
    ].to_string(index=False)
)

# STEP 26 - ORBITAL ANGULAR VELOCITY

import numpy as np

final_candidates["angular_velocity"] = (
    2 * np.pi *
    final_candidates["orbital_frequency_hz"]
)

print("\nORBITAL ANGULAR VELOCITY")

print(
    final_candidates[
        ["pl_name", "angular_velocity"]
    ].to_string(index=False)
)


# STEP 27 - KEPLER'S THIRD LAW VALIDATION

G = 6.67430e-11
AU = 1.495978707e11
DAY = 86400
SOLAR_MASS = 1.98847e30

# Calculate stellar masses using Kepler's Third Law
final_candidates["stellar_mass_solar"] = (
    (4 * np.pi**2 *
     (final_candidates["pl_orbsmax"] * AU)**3) /
    (G * (final_candidates["pl_orbper"] * DAY)**2)
) / SOLAR_MASS

print("\nSTELLAR MASS ESTIMATION")

print(
    final_candidates[
        ["hostname", "pl_name", "stellar_mass_solar"]
    ].to_string(index=False)
)

# Retrieve NASA catalogue stellar masses
print("\nNASA CATALOGUE STELLAR MASSES")

comparison = df[
    df["pl_name"].isin(
        ["TOI-700 d", "LP 890-9 c", "GJ 3378 b"]
    )
][
    ["pl_name", "hostname", "st_mass"]
].copy()

print(comparison.to_string(index=False))

# Compare calculated and catalogue values
print("\nKEPLER'S LAW VALIDATION")

comparison = comparison.merge(
    final_candidates[
        ["pl_name", "stellar_mass_solar"]
    ],
    on="pl_name",
    how="left"
)

comparison["percentage_difference"] = (
    abs(
        comparison["stellar_mass_solar"] -
        comparison["st_mass"]
    ) / comparison["st_mass"] * 100
)

print(
    comparison[
        [
            "hostname",
            "st_mass",
            "stellar_mass_solar",
            "percentage_difference"
        ]
    ].to_string(index=False)
)


# STEP 28 - ORBITAL VELOCITY

final_candidates["orbital_velocity_ms"] = (
    (2 * np.pi * final_candidates["pl_orbsmax"] * AU) /
    (final_candidates["pl_orbper"] * DAY)
)

print("\nORBITAL VELOCITY ANALYSIS")

print(
    final_candidates[
        ["pl_name", "orbital_velocity_ms"]
    ].to_string(index=False)
)

# STEP 29 - ORBITAL ACCELERATION

final_candidates["orbital_acceleration"] = (
    final_candidates["orbital_velocity_ms"]**2 /
    (final_candidates["pl_orbsmax"] * AU)
)

print("\nORBITAL ACCELERATION ANALYSIS")

print(
    final_candidates[
        ["pl_name", "orbital_acceleration"]
    ].to_string(index=False)
)

# STEP 30 - ORBITAL ACCELERATION IN EARTH-G

EARTH_G = 9.80665

final_candidates["orbital_acceleration_g"] = (
    final_candidates["orbital_acceleration"] / EARTH_G
)

print("\nORBITAL ACCELERATION IN EARTH-G")

print(
    final_candidates[
        ["pl_name", "orbital_acceleration_g"]
    ].to_string(index=False)
)

# STEP 31 - PLANETARY ESCAPE VELOCITY

G = 6.67430e-11
JUPITER_MASS = 1.89813e27
EARTH_RADIUS = 6.371e6

final_candidates["mass_kg"] = (
    final_candidates["pl_bmassj"] * JUPITER_MASS
)

final_candidates["radius_m"] = (
    final_candidates["pl_rade"] * EARTH_RADIUS
)

final_candidates["escape_velocity_ms"] = np.sqrt(
    (2 * G * final_candidates["mass_kg"]) /
    final_candidates["radius_m"]
)

print("\nPLANETARY ESCAPE VELOCITY")

print(
    final_candidates[
        ["pl_name", "escape_velocity_ms"]
    ].to_string(index=False)
)

# STEP 32 - ESCAPE VELOCITY COMPARISON

EARTH_ESCAPE_VELOCITY = 11186  # m/s

final_candidates["escape_velocity_earth_ratio"] = (
    final_candidates["escape_velocity_ms"] /
    EARTH_ESCAPE_VELOCITY
)

print("\nESCAPE VELOCITY COMPARISON")

print(
    final_candidates[
        [
            "pl_name",
            "pl_rade",
            "pl_bmassj",
            "escape_velocity_ms",
            "escape_velocity_earth_ratio"
        ]
    ].to_string(index=False)
)

# STEP 33 - PLANETARY SURFACE GRAVITY

final_candidates["surface_gravity"] = (
    G * final_candidates["mass_kg"] /
    (final_candidates["radius_m"] ** 2)
)

final_candidates["surface_gravity_earth_ratio"] = (
    final_candidates["surface_gravity"] / 9.80665
)

print("\nPLANETARY SURFACE GRAVITY")

print(
    final_candidates[
        [
            "pl_name",
            "surface_gravity",
            "surface_gravity_earth_ratio"
        ]
    ].to_string(index=False)
)

# STEP 34 - COMPLETE PLANETARY PHYSICAL COMPARISON

print("\nPLANETARY PHYSICAL COMPARISON")

print(
    final_candidates[
        [
            "pl_name",
            "pl_rade",
            "pl_bmassj",
            "pl_eqt",
            "surface_gravity",
            "escape_velocity_ms",
            "orbital_velocity_ms",
            "orbital_acceleration"
        ]
    ].to_string(index=False)
)

# STEP 35 - SURFACE GRAVITATIONAL POTENTIAL

final_candidates["gravitational_potential"] = (
    -G * final_candidates["mass_kg"] /
    final_candidates["radius_m"]
)

print("\nSURFACE GRAVITATIONAL POTENTIAL")

print(
    final_candidates[
        ["pl_name", "gravitational_potential"]
    ].to_string(index=False)
)

# STEP 36 - GRAVITATIONAL POTENTIAL COMPARISON

EARTH_POTENTIAL = -6.25e7

final_candidates["potential_earth_ratio"] = (
    final_candidates["gravitational_potential"] /
    EARTH_POTENTIAL
)

print("\nGRAVITATIONAL POTENTIAL COMPARISON")

print(
    final_candidates[
        ["pl_name", "potential_earth_ratio"]
    ].to_string(index=False)
)


# STEP 37.1 - PLANETARY PHYSICS COMPARISON

physics_comparison = final_candidates[
    [
        "pl_name",
        "surface_gravity",
        "escape_velocity_ms",
        "gravitational_potential",
        "orbital_velocity_ms",
        "orbital_acceleration"
    ]
].copy()

print("\nPLANETARY PHYSICS COMPARISON")

print(
    physics_comparison.to_string(
        index=False,
        float_format=lambda x: f"{x:.3f}"
    )
)


# STEP 37.3 - SCIENTIFIC INTERPRETATION

print("\nSCIENTIFIC INTERPRETATION")

for _, planet in physics_comparison.iterrows():

    print(f"\nPlanet: {planet['pl_name']}")

    print(
        f"Surface gravity: "
        f"{planet['surface_gravity']:.2f} m/s²"
    )

    print(
        f"Escape velocity: "
        f"{planet['escape_velocity_ms'] / 1000:.2f} km/s"
    )

    print(
        f"Orbital velocity: "
        f"{planet['orbital_velocity_ms'] / 1000:.2f} km/s"
    )

    print(
        f"Orbital acceleration: "
        f"{planet['orbital_acceleration']:.4f} m/s²"
    )


# STEP 38.1 - SURFACE GRAVITY COMPARISON CHART

import matplotlib.pyplot as plt
from pathlib import Path

# Create visualization folder
Path("visualizations").mkdir(exist_ok=True)

plt.figure(figsize=(10, 6))

plt.bar(
    physics_comparison["pl_name"],
    physics_comparison["surface_gravity"]
)

# Earth's surface gravity reference
plt.axhline(
    y=9.80665,
    linestyle="--",
    label="Earth (9.81 m/s²)"
)

plt.title("Surface Gravity Comparison of Exoplanet Candidates")
plt.xlabel("Exoplanet")
plt.ylabel("Surface Gravity (m/s²)")

plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "visualizations/surface_gravity_comparison.png",
    dpi=300
)

plt.show()

print("\nSurface gravity chart saved successfully!")




# STEP 38.2 - ESCAPE VELOCITY COMPARISON

plt.figure(figsize=(10, 6))

escape_velocity_kms = (
    physics_comparison["escape_velocity_ms"] / 1000
)

plt.bar(
    physics_comparison["pl_name"],
    escape_velocity_kms
)

# Earth's escape velocity
plt.axhline(
    y=11.186,
    linestyle="--",
    label="Earth (11.19 km/s)"
)

plt.title("Escape Velocity Comparison of Exoplanet Candidates")
plt.xlabel("Exoplanet")
plt.ylabel("Escape Velocity (km/s)")

plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "visualizations/escape_velocity_comparison.png",
    dpi=300
)

plt.show()

print("\nEscape velocity chart saved successfully!")



# STEP 38.3 - ORBITAL VELOCITY COMPARISON

plt.figure(figsize=(10, 6))

orbital_velocity_kms = (
    physics_comparison["orbital_velocity_ms"] / 1000
)

plt.bar(
    physics_comparison["pl_name"],
    orbital_velocity_kms
)

# Earth's average orbital velocity
plt.axhline(
    y=29.78,
    linestyle="--",
    label="Earth (29.78 km/s)"
)

plt.title("Orbital Velocity Comparison of Exoplanet Candidates")
plt.xlabel("Exoplanet")
plt.ylabel("Orbital Velocity (km/s)")

plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "visualizations/orbital_velocity_comparison.png",
    dpi=300
)

plt.show()

print("\nOrbital velocity chart saved successfully!")



# STEP 38.4 - ORBITAL ACCELERATION COMPARISON

plt.figure(figsize=(10, 6))

plt.bar(
    physics_comparison["pl_name"],
    physics_comparison["orbital_acceleration"]
)

plt.title("Orbital Acceleration Comparison of Exoplanet Candidates")
plt.xlabel("Exoplanet")
plt.ylabel("Orbital Acceleration (m/s²)")

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "visualizations/orbital_acceleration_comparison.png",
    dpi=300
)

plt.show()

print("\nOrbital acceleration chart saved successfully!")



# STEP 38.5 - GRAVITATIONAL POTENTIAL COMPARISON

plt.figure(figsize=(10, 6))

potential_magnitude = (
    physics_comparison["gravitational_potential"].abs() / 1e6
)

plt.bar(
    physics_comparison["pl_name"],
    potential_magnitude
)

plt.title("Surface Gravitational Potential Comparison")
plt.xlabel("Exoplanet")
plt.ylabel("Potential Magnitude (Million J/kg)")

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "visualizations/gravitational_potential_comparison.png",
    dpi=300
)

plt.show()

print("\nGravitational potential chart saved successfully!")



# STEP 39 - FINAL EXOPLANET COMPARISON DATASET

from pathlib import Path

final_report = final_candidates[
    [
        "pl_name",
        "pl_rade",
        "pl_insol",
        "pl_eqt",
        "st_teff",
        "surface_gravity",
        "escape_velocity_ms",
        "gravitational_potential",
        "orbital_velocity_ms",
        "orbital_acceleration"
    ]
].copy()

# Save final comparison dataset
Path("results").mkdir(exist_ok=True)

final_report.to_csv(
    "results/final_candidate_comparison.csv",
    index=False
)

print("\nFINAL EXOPLANET COMPARISON DATASET")

print(final_report.to_string(index=False))

print("\nFinal comparison dataset saved successfully!")



# STEP 40.1 - PLANETARY MASS RELIABILITY ANALYSIS

mass_quality = final_candidates[
    [
        "pl_name",
        "pl_bmassj",
        "pl_bmassprov",
        "pl_bmassjlim",
        "pl_bmassjerr1",
        "pl_bmassjerr2"
    ]
].copy()

print("\nPLANETARY MASS RELIABILITY ANALYSIS")

print(mass_quality.to_string(index=False))

print("\nMASS PROVENANCE SUMMARY")

print(
    mass_quality["pl_bmassprov"]
    .value_counts()
)


# STEP 40.3 - MASS RELIABILITY CLASSIFICATION

def classify_mass(row):

    if row["pl_bmassjlim"] == 1:
        return "Lower-limit mass"

    elif row["pl_bmassprov"] == "M-R relationship":
        return "Model-estimated mass"

    elif row["pl_bmassprov"] == "Msini":
        return "Minimum mass (Msini)"

    else:
        return "Other mass measurement"

mass_quality["mass_classification"] = mass_quality.apply(
    classify_mass,
    axis=1
)

print("\nMASS RELIABILITY CLASSIFICATION")

print(
    mass_quality[
        ["pl_name", "mass_classification"]
    ].to_string(index=False)
)


# STEP 41 - SAVE MASS RELIABILITY RESULTS

mass_quality.to_csv(
    "results/mass_reliability_analysis.csv",
    index=False
)

print("\nMass reliability analysis saved successfully!")
print("File: results/mass_reliability_analysis.csv")
