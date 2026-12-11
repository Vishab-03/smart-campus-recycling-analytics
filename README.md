# Smart Campus Recycling Analytics (Task 3)

## Purpose
A reusable Python data-analysis application that processes an open municipal-waste dataset and produces recycling trend tables, a country/area summary and a chart. It is designed as an analytics extension to the Smart Campus Recycling Management System from Task 1.

## Dataset
Use the OECD dataset **Waste – Municipal waste: generation and treatment**:
https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ENV.EPI&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_MUNW%40DF_MUNW&df%5Bvs%5D=1.0

The OECD page reports 37,204 unfiltered data points and provides a CSV/API export. Download a CSV export from the Data Explorer and save it as `data/oecd_municipal_waste.csv`.

The loader accepts OECD SDMX CSV column labels such as `Reference area`, `Time period`, `Measure`, `Observation value` and `Unit of measure`, as well as common short names.

## Windows 11 setup
Open PowerShell in this project folder:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\\Scripts\\Activate.ps1
```

Run the application:
```powershell
$env:PYTHONPATH = "src"
python run_analysis.py data/oecd_municipal_waste.csv
```

Run tests:
```powershell
$env:PYTHONPATH = "src"
pytest -v
```

## Outputs
The `reports` folder receives:
- `recycling_trend.csv`
- `country_summary.csv`
- `recycling_summary.png`

## Important interpretation note
OECD observations may use different units and measures. Compare values only within the same measure and unit. The current example aggregates observations labelled as recycling; it does not claim to predict future recycling performance. A machine-learning forecast would require an additional validated modelling stage and suitable features.

## Task 4 continuity
The tests in `tests/` provide a starting point for Task 4 automated testing. Task 4 can add SCA, SAST and DAST scans and integrate these tests into a CI/CD pipeline.
