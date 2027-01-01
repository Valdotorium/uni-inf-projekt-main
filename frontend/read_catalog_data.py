from classes import Catalog
import pandas as pd


class lineEntry:
    def __init__(self, line_name: str, line_id: str, direction_id: str, stop_names: list[str]):
        self.line_name = line_name
        self.line_id = line_id
        self.direction_id = direction_id
        self.stop_names = stop_names.tolist() # Assuming this function exists to fetch stop names for the line

def createLists(station_path, line_path):
    """
    Erstellt eine Liste aller vorhandenen Linien aus dem Linienkatalog und gibt diese zurück.
    Erstellt eine Liste aller vorhandenen Bahnhöfe aus dem Bahnhofsverzeichnis und gibt diese zurück.
    """

    print("Erstelle Linienliste aus Katalogdateien...")
    global catalog
    catalog = Catalog(station_path, line_path)
    line_list = []
    
    for _, row in catalog.lines.iterrows():
        #store the rows as lists
        line_name = row["line_display_name"].split("·")[0].strip() #line display name, everything in front of te first · in the string
        line_id = row["line_id"]
        direction_id = row["direction_id"]
        stop_names = row["station_names"] # Assuming this is a list of station names
        
        # Haltestellennamen von ids abrufen
        #stop_names = catalog.stations[catalog.stations["eva"].isin(stop_ids)]["xml_station_name"].tolist()

        #haltestellennamen direkt aus dem Katalog abrufen, da die Daten bereits die Haltestellennamen enthalten
        line_entry = lineEntry(line_name, line_id, direction_id, stop_names)
        line_list.append(line_entry)
        print(f"Linie hinzugefügt: {line_name} mit Start- und Endbahnhof: {stop_names[0]} → {stop_names[-1]}")

    station_list = catalog.stations["xml_station_name"].tolist()
    print(f"Anzahl der Bahnhöfe: {len(station_list)}")
    return station_list, line_list
