
import pandas as pd

# Load NASA dataset
df = pd.read_csv("data/exoplanets.csv")

# 1. Dataset dimensions
print("DATASET SHAPE:")
print(df.shape)

# 2. Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# 3. First five records
print("\nFIRST FIVE PLANETS:")
print(df.head())

# 4. Dataset information
print("\nDATASET INFORMATION:")
df.info()

# 5. Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# 6. Duplicate records
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# 7. Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())
