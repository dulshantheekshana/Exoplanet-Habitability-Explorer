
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