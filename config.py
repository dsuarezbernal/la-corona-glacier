"""Shared settings for the La Corona final report. Imported by every notebook as cfg."""
from pathlib import Path

# --- Google Earth Engine ----------------------------------------------------
CORONA_PROJECT = 'vistorium-maps'     # GEE project ID

# --- Folders ----------------------------------------------------------------
DATA_DIR = Path('data')
TABLES_DIR = Path('tables')
FIGURES_DIR = Path('figures')
OLD_LANDSAT_DIR = Path('..') / 'imagery_data' / 'raw_imagery'   # the 1988 and 2003 scenes

# --- Study area (longitude, latitude in degrees) ----------------------------
CENTRE_LON, CENTRE_LAT = -70.996, 8.549     # Pico Humboldt
HALF_BOX = 0.0136                           # ≈1.5 km, so a 3 x 3 km box
RING_WIDTH_M = 300          # width of the band around the 1988 footprint (cloud zone and snow ring)
ZONE_HALF = 0.0055          # ≈600 m, so a 1.2 x 1.2 km screening box around the recent ice

# --- Output grid --------------------------------------------------------------
CRS = 'EPSG:32619'          # UTM zone 19N, units in metres
RES_S2 = 20                 # Sentinel-2 NDSI resolution (limited by SWIR band B11)
RES_LANDSAT = 30

# --- Dates --------------------------------------------------------------------
DRY_SEASON_MONTHS = [12, 1, 2, 3]
S2_START, LANDSAT_START, END = '2018-12-01', '2013-04-01', '2026-01-01'

# --- Screening rules --------------------------------------------------------
MIN_CLEAR_FRACTION = 0.95   # at least 95% of the glacier zone cloud-free
MAX_RING_SNOW = 0.01        # at most 1% fresh snow in the ring around the glacier

# --- Classification -----------------------------------------------------------
NDSI_THRESHOLD = 0.40       # Hall et al. (1995)
NIR_MIN = 0.11              # NIR reflectance test: removes dark shadow and water (Hall et al., 1995)
EXTINCTION_KM2 = 0.01       # Paul et al. (2009); Van Tricht et al. (2026)