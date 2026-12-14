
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
