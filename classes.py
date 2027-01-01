import pandas as pd
class result:
    def __init__(self, type, data):
        self.type = type # "bar_chart" | "line_chart" | "line_progression" | "table" | "text"
        self.data = data

class Catalog:
    def __init__(self, station_path, line_path):
        
        # Bahnhofsverzeichnis einlesen
        self.stations = pd.read_parquet(
            station_path, columns=["eva", "xml_station_name"])

        # Linienverzeichnis einlesen
        self.lines = pd.read_parquet(
            line_path, columns=[
                "line_id", # Eindeutige ID einer Linie (Hin- und Rückfahrt)
                "ride_ids", #Zuordnung der linien zwischen line_data.parquet und main_data.parquet für analyse
                "direction_id", # Eindeutige ID einer bestimmten Fahrtrichtung
                "service_type", # Nur Zuggattung (ICE, IC, RE, RB, S ...)
                "line_number", # Ermittelte Liniennummer (z.B. S7, MEX13)
                "line_display_name", # Anzeigename der gesamten Linie mit Start- und Endbahnhof (↔)
                "display_name", # Anzeigename einer einzelnen Fahrtrichtung (→)
                "served_evas", # EVA-Nummern nicht aller erfassten Haltestellen der Linienrichtung
                "observed_sequences", # Welche Bahnhöfe in Linienrichtung nacheinander angefahren werden
                "show_in_ui", # Boolean: Soll die Linie angezeigt werden ?(wegen evtl. nicht richtiger fahrt-/linienzuordnung)
                "station_names", # station names corresponding to the served_evas
                "serverd_station_names", # all station names for every trip on a line
                "observed_station_names" # Separate chronological lists of station names within a line for each unique stopping pattern
            ]
        )
