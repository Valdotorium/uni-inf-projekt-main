import pandas as pd

class Catalog:
    def __init__(self, station_path, line_path):
        
        # Bahnhofsverzeichnis einlesen
        self.stations = pd.read_parquet(
            station_path, columns=["eva", "xml_station_name"])

        # Linienverzeichnis einlesen
        self.lines = pd.read_parquet(
            line_path,columns=[
                "line_id",
                "direction_id",
                "service_type",
                "line_number",
                "line_display_name",
                "display_name",
                "served_evas",
                "observed_sequences",
                "show_in_ui"
            ]
        )