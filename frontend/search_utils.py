

from frontend.read_catalog_data import lineEntry


def find_station_in_line(station: str, seq: list[str]| None) -> bool:
    """Überprüft, ob eine Haltestelle in einer Linienrichtung vorkommt."""
    if station in seq:
        return True
    return False


def find_route_in_line(origin: str, destination: str, seq: list[str] | None) -> bool:

    """
    Überprüft, ob eine Strecke in einer Linienrichtung vorkommt.
    """
    try:
        origin_index = seq.index(origin)
        destination_index = seq.index(destination)
        if origin_index < destination_index:
            return True
    except ValueError:
        pass

    return False

def get_line_direction(line: lineEntry, data: list[str]) -> str:
    """
    ermittelt die Endhaltestelle der Linie.
    Sollte die Linie eine Runde fahren, wird die nächste Haltestelle nach der Startstation angezeigt
    """
    #eine Linie fährt eine Runde, wenn die gleiche Haltestelle im Verlauf min. zweimal vorkommt
    if len(line.stop_names) != len(set(line.stop_names)):
        # Linie fährt eine Runde, zeige die nächste Haltestelle nach der Startstation an
        try:
            start_index = line.stop_names.index(data[0])
            if start_index == len(line.stop_names) - 1:
                next_index = 0
            else:
                next_index = (start_index + 1) 
            return f"via {line.stop_names[next_index]}"
        except ValueError:
            return "Unbekannte Richtung"
    else:
        # Linie fährt keine Runde, zeige die Endhaltestelle an
        return line.stop_names[-1]

def filter_by_service_type(lines: list[dict], service_type: str | None) -> list[dict]:
    """Filtert Linien nach Zuggattung, falls angegeben."""
    if not service_type:
        return lines
    service_type_upper = service_type.strip().upper()
    filtered_lines = [
        line for line in lines if line["type"] and service_type_upper == line["type"].upper()
    ]
    print(
        f'Filtered lines by service type {service_type_upper}, {len(filtered_lines)} lines remain.'
    )
    return filtered_lines

def filter_by_name(lines: list[dict], name_filter: str | None) -> list[dict]:
    """Filtert Linien nach Name, falls angegeben."""
    if not name_filter:
        return lines
    name_filter_upper = name_filter.strip().upper()
    filtered_lines = [
        line for line in lines if name_filter_upper in line["name"].upper()
    ]
    print(
        f'Filtered lines by name {name_filter_upper}, {len(filtered_lines)} lines remain.'
    )
    return filtered_lines
