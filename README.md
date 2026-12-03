# CISC7204 Assignment 02 · Fremont Bridge crossings and weather

**Pair08 revised proposal · Semester Project.** The preliminary analysis and proposal are complete. Further validation remains open.

## Research question

During 2022–2024, how were precipitation and daily temperature associated with recorded micromobility crossings at Seattle’s Fremont Bridge after accounting for calendar factors?

## Data and reuse

- City of Seattle / SDOT [Fremont Bridge counter, 65db-xm6k](https://data.seattle.gov/d/65db-xm6k). The archived city metadata in `data/counter_metadata.json` lists the dataset as Public Domain. The hourly series reports aggregate crossing counts.
- NOAA / NCEI [GHCN Daily, Seattle–Tacoma Airport, USW00024233](https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND:USW00024233/detail). NOAA data are generally public domain under [NOAA’s usage guidance](https://www.noaa.gov/disclaimer). The station file contains daily weather observations.

The original snapshots and their URLs, retrieval date and SHA-256 values are documented in [the source manifest](data/source_manifest.json). Figures are derived from these sources.

## Method and findings

The notebook validates hourly totals, decodes NOAA units and quality flags, joins the sources by reported date, and retains 1,087 of 1,096 days. A negative-binomial model uses a 1 mm wet-day threshold, quadratic temperature and calendar controls for month, year, weekday and observed federal holidays. The primary intervals come from 300 circular moving-block bootstrap refits with 14-day blocks.

Wet days averaged 1,528 observed crossings versus 2,822 below 1 mm. The adjusted count ratio was **0.656** (95% interval 0.619–0.693), or about 34.4% fewer expected crossings. The adjusted ratio at 20°C versus 15°C was **1.096** (1.062–1.139). Counts include repeat trips.

![Daily crossing patterns, weather, and adjusted ratios](results/weather_crossings_dashboard.png)

The four panels connect the raw seasonal and weather patterns to the adjusted precipitation and temperature comparisons.

![Residual diagnostics and autocorrelation](results/model_diagnostics.png)

The residual lag-one autocorrelation was about 0.326. Airport weather may differ from conditions at the bridge. The single-site observational design and unmeasured events limit causal and geographic interpretation.

The [submitted Pair08 figure](results/pair08-visualization.png) presents the same empirical analysis as the preliminary proposal. This stage revises the joint proposal and explains the visual evidence in more detail.

## Reproduce the analysis

Use Python 3.13 and run from this directory.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_analysis.py
```

On Windows activate with `.venv\Scripts\activate`. The runner executes the original analysis code in [analysis.ipynb](analysis.ipynb), checks the included source snapshots, and writes figures and tables to `results/`. After dependency installation the included snapshots allow offline analysis. The bootstrap runtime depends on hardware. The saved [summary](results/analysis_summary.json) records the original submission outputs and software versions. Dependency pins reflect the local reproduction environment.
