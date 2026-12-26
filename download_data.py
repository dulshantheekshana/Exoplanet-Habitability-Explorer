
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
    pl_radeerr1,
    pl_radeerr2,
    pl_bmassj,
    pl_bmassprov,
    pl_bmassjerr1,
    pl_bmassjerr2,
    pl_bmassjlim,
    pl_orbper,
    pl_eqt,
    st_teff,
    st_mass,
    sy_dist,
    pl_insol,
    pl_insolerr1,
    pl_insolerr2,
    pl_orbsmax,
    st_lum
FROM pscomppars
"""

print("Connecting to NASA Exoplanet Archive...")

response = requests.get(
    url,
    params={
        "query": query,
        "format": "csv"
    },
    timeout=60
)

if response.status_code != 200:
    print("\nNASA ERROR DETAILS:")
    print(response.text)
    raise SystemExit

df = pd.read_csv(StringIO(response.text))

Path("data").mkdir(exist_ok=True)
df.to_csv("data/exoplanets.csv", index=False)

print("\nNASA data downloaded successfully!")
print("Total records:", len(df))

print("\nFirst five records:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nStellar mass column available:", "st_mass" in df.columns)
