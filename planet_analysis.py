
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