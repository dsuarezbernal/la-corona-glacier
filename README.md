# Testing Landsat 30 m imagery to monitor tropical glacier extinction

This study uses Landsat and Sentinel-2 imagery, and Normalised-Difference Snow Index (NDSI), to date the extinction of La Corona glacier, in Sierra Nevada de Mérida, Venezuela, and measure the Landsat (30 m) uncertainty range for detecting very small ice bodies.

## Repository structure

| Path | Contents |
| --- | --- |
| `config.py` | Shared settings: GEE project ID, study box and screening zone, CRS, NDSI threshold (0.40), NIR test (0.11), 0.01 km² threshold |
| `01_data.ipynb` | Scene screening, visual quality check (all decisions recorded in the code) and downloads from Google Earth Engine |
| `02_analysis_figures.ipynb` | Ice mapping, resolution test, one-pixel uncertainty, threshold sweep, trend fit, Figures 1–5 and Table 1 |
| `data/` | Downloaded imagery (NetCDF) and regional relief and borders (created by `01_data.ipynb`) |
| `tables/` | Screening tables, selected and rejected scenes, areas, threshold sweep, trend fit, Table 1 (CSV) |
| `figures/` | Report figures (PNG, 300 dpi) and working figures (`work_*.png`) |
| `environment.yml` | Python packages and versions |

## How to run

1. Create the environment: `conda env create -f environment.yml`, then `conda activate la-corona`.
2. You need a Google Earth Engine account and a Cloud project registered for Earth Engine. Put your project ID in `CORONA_PROJECT` in `config.py`.
3. Run `01_data.ipynb` from top to bottom. The first cell asks you to authenticate with Earth Engine. This downloads all imagery and writes `data/` and `tables/`.
4. Shut down the kernel of `01_data.ipynb`, then run `02_analysis_figures.ipynb` from top to bottom. This writes `figures/` and the remaining tables.

Run the two notebooks one at a time: `01_data.ipynb` overwrites NetCDF files that `02_analysis_figures.ipynb` keeps open.

## Data (all accessed through Google Earth Engine)

| Dataset | Earth Engine ID | Use |
| --- | --- | --- |
| Sentinel-2 Level-2A surface reflectance | `COPERNICUS/S2_SR_HARMONIZED` | Ice mapping at 20 m (and aggregated to 30 m) |
| Cloud Score+ for Sentinel-2 | `GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED` | Clear-sky screening (cs_cdf ≥ 0.6) |
| Landsat 8 and 9 Collection 2 Level-2 | `LANDSAT/LC08/C02/T1_L2`, `LANDSAT/LC09/C02/T1_L2` | Ice mapping at 30 m |
| ETOPO1 global relief | `NOAA/NGDC/ETOPO1` | Figure 1 relief |
| LSIB simplified international boundaries | `USDOS/LSIB_SIMPLE/2017` | Figure 1 borders |

## Notes

- Scene selection includes a visual quality check. The decisions (selected dates and rejected dates with reason codes C cloud, H haze, S shadow, N fresh snow, D data gap) are written in `01_data.ipynb` and saved in `tables/`, so re-running reproduces the same scenes.
- [Add anything else you want the reader to know.]
