
import requests
import pandas as pd
from pathlib import Path
from io import StringIO

url = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"

query = """
SELECT
    pl_name,
    hostname,
    pl_rade,
    pl_bmassj,
    pl_orbper,
    pl_eqt,
    st_teff,
    sy_dist
FROM pscomppars
"""

print("Connecting to NASA Exoplanet Archive...")

response = requests.get(
    url,
    params={"query": query, "format": "csv"},
    timeout=60
)

response.raise_for_status()

df = pd.read_csv(StringIO(response.text))

Path("data").mkdir(exist_ok=True)
df.to_csv("data/exoplanets.csv", index=False)

print("\nNASA data downloaded successfully!")
print("Total records:", len(df))

print("\nFirst five records:")
print(df.head())

print("\nDataset information:")
df.info()
