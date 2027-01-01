from pathlib import Path
from frontend.read_catalog_data import Catalog

# Dateipfade festlegen
station_path = Path("catalogs/station_catalog.parquet")
line_path = Path("catalogs/line_catalog.parquet")

# Verzeichnisse einlesen
catalog = Catalog(station_path, line_path)