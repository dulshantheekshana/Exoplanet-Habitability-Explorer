# Exoplanet Discovery & Habitability Explorer

An astronomy-focused data analysis project using **NASA Exoplanet Archive data** to identify and investigate potentially rocky exoplanets located within the habitable zone.

The project combines Python-based data analysis, planetary physics calculations, scientific screening methods, and data visualizations to explore the characteristics of three selected exoplanet candidates.

## Project Highlights

- Retrieved exoplanet data directly from NASA Exoplanet Archive.
- Analysed a dataset containing **6,488 exoplanet records**.
- Applied planetary radius and stellar insolation filters.
- Used the Kopparapu habitable-zone model for candidate screening.
- Investigated orbital dynamics and planetary physical properties.
- Evaluated mass provenance and reliability.
- Created scientific visualizations using Matplotlib.

## Selected Exoplanet Candidates

The analysis identified three candidates that satisfy the project's selected screening criteria:

| Exoplanet | Radius (Earth radii) | Insolation (Earth = 1) | Equilibrium Temperature (K) |
|---|---:|---:|---:|
| TOI-700 d | 1.145 | 0.850 | 268.8 |
| LP 890-9 c | 1.367 | 0.906 | 272.0 |
| GJ 3378 b | 1.320 | 0.910 | 272.0 |

These are potential habitability candidates based on simplified scientific screening criteria. They are not confirmed habitable planets.

## Data Source

**NASA Exoplanet Archive**

- Database: `pscomppars`
- Access method: Table Access Protocol (TAP)
- Source: https://exoplanetarchive.ipac.caltech.edu/

The dataset includes planetary radius, mass, orbital period, equilibrium temperature, stellar temperature, stellar luminosity, distance, and insolation.

## Methodology

### 1. Data Collection and Processing
- Retrieved planetary data using NASA's TAP service.
- Processed and inspected the dataset using Pandas.
- Examined missing values, data types, and available physical parameters.

### 2. Candidate Selection
Applied the following screening criteria:

- Planetary radius below 1.6 Earth radii.
- Stellar insolation between 0.8 and 1.2 times Earth's insolation.
- Located within the conservative habitable zone according to the selected Kopparapu model.

### 3. Habitability Analysis
- Calculated habitable-zone boundaries using host-star effective temperature.
- Compared planetary insolation with habitable-zone limits.
- Evaluated the selected candidates against the model.

### 4. Orbital Physics
Investigated:
- Orbital frequency.
- Angular velocity.
- Stellar mass estimation using Kepler's Third Law.
- Orbital velocity.
- Orbital acceleration.

### 5. Planetary Physics
Calculated and compared:
- Surface gravity.
- Escape velocity.
- Surface gravitational potential.

### 6. Mass Reliability Analysis
Examined NASA's mass provenance classifications and available uncertainty information to understand the reliability of derived planetary properties.

## Scientific Visualizations

### Surface Gravity Comparison
![Surface Gravity Comparison](visualizations/surface_gravity_comparison.png)

### Escape Velocity Comparison
![Escape Velocity Comparison](visualizations/escape_velocity_comparison.png)

### Orbital Velocity Comparison
![Orbital Velocity Comparison](visualizations/orbital_velocity_comparison.png)

### Orbital Acceleration Comparison
![Orbital Acceleration Comparison](visualizations/orbital_acceleration_comparison.png)

### Gravitational Potential Comparison
![Gravitational Potential Comparison](visualizations/gravitational_potential_comparison.png)

## Key Scientific Findings

- Three exoplanets satisfied the combined screening criteria.
- All three candidates have relatively small planetary radii and Earth-like insolation.
- LP 890-9 c has the highest calculated orbital velocity among the selected candidates.
- The calculated planetary properties depend strongly on the reliability of the available mass measurements.
- The candidates require further atmospheric, stellar activity, and climate investigations before any conclusions about actual habitability can be made.

## Project Results

The project generates the following output files:

| File | Description |
|---|---|
| `final_candidate_comparison.csv` | Comparison of selected candidates |
| `mass_reliability_analysis.csv` | Mass provenance and reliability |
| `scientific_findings.txt` | Summary of scientific findings |
| `project_limitations.txt` | Scientific and analytical limitations |
| `methodology.txt` | Project methodology |

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Requests
- NASA Exoplanet Archive TAP API
- Git and GitHub

## Project Structure

```text
Exoplanet-Habitability-Explorer/
│
├── data/
│   └── exoplanets.csv
│
├── results/
│   ├── final_candidate_comparison.csv
│   ├── mass_reliability_analysis.csv
│   ├── scientific_findings.txt
│   ├── project_limitations.txt
│   └── methodology.txt
│
├── visualizations/
│   ├── surface_gravity_comparison.png
│   ├── escape_velocity_comparison.png
│   ├── orbital_velocity_comparison.png
│   ├── orbital_acceleration_comparison.png
│   └── gravitational_potential_comparison.png
│
├── download_data.py
├── explore_data.py
├── planet_analysis.py
├── .gitignore
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/dulshantheekshana/Exoplanet-Habitability-Explorer.git
```

### 2. Navigate into the project folder

```bash
cd Exoplanet-Habitability-Explorer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install pandas numpy matplotlib requests
```

### 6. Download the latest dataset

```bash
python download_data.py
```

### 7. Run the analysis

```bash
python planet_analysis.py
```

## Scientific Limitations

- Habitable-zone location does not confirm the presence of liquid water or life.
- Equilibrium temperature is not the same as actual surface temperature.
- Atmospheric composition and climate conditions are not modelled.
- Stellar activity, flares, and ultraviolet radiation are not investigated.
- Some planetary masses are estimated, minimum values, or lower limits.
- Orbital velocity and acceleration calculations assume circular orbits.
- The NASA composite dataset combines measurements and estimates from different studies.

Derived planetary properties should therefore be interpreted alongside their mass reliability classifications.

## Project Goal

The goal of this project is to apply data science and physics concepts to real astronomical data while developing a better understanding of exoplanet discovery, planetary systems, and the scientific challenges of assessing habitability.

**Data source:** NASA Exoplanet Archive

**Project:** Exoplanet Discovery & Habitability Explorer