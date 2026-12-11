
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