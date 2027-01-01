from nicegui import ui
from collections.abc import Callable
from .read_catalog_data import lineEntry

"""
Hier werden wiederverwendbare UI-Komponenten fürs Frontend definiert,
wie etwa Karten mit Diagrammen, die in mehreren Ansichten verwendet werden können.,
die Struktur der Ergebnissdarstellung
"""


#format of the data passed from search to analysis
class query:
    def __init__(
        self,
        type: str, # "route" | "station"
        data: list[str], #eine oder zwei stationen (je nach Suchmodus)
        included_direction_ids: list[str], #die IDs der ausgewählten Linien
        limit_by_time: tuple[str, str] | None, #Wenn gefiltert: Start und Endzeit
        limit_by_weekday: int | None, #Wenn gefiltert: Wochentag (0=Montag, 6=Sonntag)
    ) -> None:
        self.type = type
        self.data = data
        self.included_direction_ids = included_direction_ids
        self.limit_by_time = limit_by_time
        self.limit_by_weekday = limit_by_weekday

def metric_card(label: str, value: str, detail: str, color: str) -> None:
    """Erstellt eine Kennzahlenkarte aus Titel, Wert, Zusatztext und Akzentfarbe."""
    with ui.card().classes('dashboard-card col-span-1 p-5'):
        ui.label(label).classes('subheading')
        ui.label(value).classes('mt-3 text-3xl font-bold tracking-tight').style(f'color: {color}')
        ui.label(detail).classes('muted mt-1 text-sm')

#Nice Aesthetic page title: page name and description
def title() -> None: 
    """Zeichnet die Einleitung der Seite mit Haupttitel und Kurzbeschreibung."""
    ui.label('FÄLLTHEUTELEIDERAUS').classes('subheading')
    ui.label('Verspätungen verstehen.').classes('mt-3 text-3xl font-bold tracking-tight md:text-5xl')
    ui.label('Finde heraus, wo und wann auf deiner Strecke Zeit verloren geht.').classes(
        'muted mt-3 text-base md:text-lg'
    )

#literal page header: page icon and name, some links in the top right
def header() -> None:

    with ui.row().classes('items-center justify-between px-4 py-6 m-0 font-bold text-md bg-sky-200 w-full rounded-lg shadow-md mb-10'):
        with ui.row().classes('items-center gap-3'):
            ui.icon('train', size='40px').classes('text-[#9aa6ba]')
            ui.label('FÄLLTHEUTELEIDERAUS')
        with ui.row().classes('items-center gap-3'):
            ui.link('GitHub', 'https://github.com/Valdotorium/uni-inf-projekt-main').classes('text-md text-[#9aa6ba] hover:text-[#172033] no-underline')

"""
Überprüft, ob eine Station in einer Linienrichtung vorkommt.
"""
def find_station_in_line(station: str, seq: list[str]| None) -> bool:
    """Überprüft, ob eine Haltestelle in einer Linienrichtung vorkommt."""
    if station in seq:
        return True
    return False

"""
Überprüft, ob eine Strecke in einer Linienrichtung vorkommt.
"""

def find_route_in_line(origin: str, destination: str, seq: list[str] | None) -> bool:

    try:
        origin_index = seq.index(origin)
        destination_index = seq.index(destination)
        if origin_index < destination_index:
            return True
    except ValueError:
        pass

    return False

#field where users can input search and filters
def search_input(
    lines: list[lineEntry],
    stops_list: list[str],
    on_search: Callable[[query], None],
) -> None:
    """Zeichnet die Suchauswahl und gibt eine gültige Anfrage an on_search weiter."""
    stops = stops_list
    line_checkboxes = {}

    #sucht passende linien für die gewählte Strecke oder Haltestelle, unabhängig vom Suchmodus
    def matching_lines(search_type: str, data: list[str]) -> list[str]:
        print(f'Finding matching lines for {search_type} with data: {data}')
        """Findet Linien, deren Fahrfolge die gewählte Station oder Strecke bedient."""
        matches = []
        for line in lines:
            line_name = line.line_name
            route = line.stop_names
            if search_type == 'station':
                serves_selection = find_station_in_line(data[0], route)
                if not serves_selection:
                    print(f'Line {line_name} does not serve station {data[0]}')
                else:
                    print(f'Line {line_name} serves station {data[0]}')
            else:
                serves_selection = find_route_in_line(data[0], data[1], route)

                if not filter_for_direction_checkbox.value:
                    #sucht in die entgegengesetzte Richtung, falls Nutzer die Richtung nicht berücksichtigt haben möchte
                    if find_route_in_line(data[1], data[0], route):
                        serves_selection = True

                if not serves_selection:
                    print(f'Line {line_name} in direction {line.stop_names[-1]} does not serve route {data[0]} to {data[1]}')
                else:
                    print(f'Line {line_name} in direction {line.stop_names[-1]} serves route {data[0]} to {data[1]}')
            if serves_selection:
                #fügt linie der Liste hinzu, wenn sie die Strecke oder Haltestelle in einer bestimmten Richtung bedient. Zeigt ebenfalls endhaltestelle an.
                matches.append({"name": line_name, "direction": line.stop_names[-1], "direction_id": line.direction_id})
        print(
            f'Found {len(matches)} matching lines for {search_type} {data[0]} {data[1] if search_type == "route" else ""}'
        )
        #jetzt haben wir alle linien, die die angegebene strecke bzw station bedienen. Jetzt wollen wir noch nach Zugtyp filtern.
        #der Zugtyp ist im textfeld "Zuggattung" angegeben. Wir müssen also die linien nach dem Zugtyp filtern, der in der linienliste enthalten ist.
        if train_type.value:
            train_type_value = train_type.value.strip().upper()
            matches = [
                line for line in matches if train_type_value in line["name"].upper()
            ]
            print(
                f'Filtered lines by train type {train_type_value}, {len(matches)} lines remain.'
            )
        #sort matches by line display name
        matches.sort(key=lambda x: x["name"])
        return matches

    def update_line_choices() -> None:
        """Zeigt nach vollständiger Auswahl nur passende, standardmäßig aktivierte Linien."""
        # Auswahl bereits angezeigter Richtungen behalten, wenn Filter neu angewendet werden.
        previous_selection = {
            direction_id: checkbox.value
            for direction_id, checkbox in line_checkboxes.items()
        }
        line_choices.clear()
        line_checkboxes.clear()

        if search_mode.value == 'route':
            origin = start_stop.value
            destination = end_stop.value

            # Wenn keine gültige Strecke gewählt wurde, werden die Linien ausgeblendet.
            if not origin or not destination or origin == destination:
                line_choices.set_visibility(False)
                return
            selected_type = 'route'
            selected_data = [origin, destination]
            heading = 'Linien auf dieser Strecke'
        else:
            station = station_stop.value
            if not station:
                line_choices.set_visibility(False)
                return
            selected_type = 'station'
            selected_data = [station]
            heading = 'Linien an dieser Haltestelle'

        #finde alle Linien die auf der Strecke oder an der Haltestelle halten und zeige sie als Checkboxen an
        #die checkboxen zeigen den Namen der Linie und die Endhaltestelle an, um die Richtung zu verdeutlichen
        #funktioniert unabhängig vom Suchmodus
        candidates = matching_lines(selected_type, selected_data)
        line_choices.set_visibility(True)
        with line_choices:
            ui.label(heading).classes('mb-2 font-semibold text-[#172033]')
            if not candidates:
                ui.label('Für diese Auswahl wurden keine passenden Linien gefunden.').classes(
                    'muted text-sm'
                )
                return
            with ui.row().classes('w-full flex-wrap gap-2'):
                for line in candidates:
                    #display the line name big and the direction small, with a checkbox to select it
                    direction_id = line["direction_id"]
                    line_checkboxes[direction_id] = ui.checkbox(
                        f'{line["name"]} → {line["direction"]}',
                        value=previous_selection.get(direction_id, True),
                    ).classes('rounded-lg bg-white px-3 py-1 shadow-sm')

    def change_search_mode() -> None:
        """Setzt alte Eingaben zurück, damit keine Linien der vorherigen Suche übrig bleiben."""
        is_route_search = search_mode.value == 'route'
        route_fields.set_visibility(is_route_search)
        station_fields.set_visibility(not is_route_search)
        start_stop.set_value(None)
        end_stop.set_value(None)
        station_stop.set_value(None)
        update_line_choices()

    def submit_search() -> None:
        """Validiert Eingaben und übergibt die gewählten Linien samt Filtern."""
        if search_mode.value == 'route':
            origin = start_stop.value
            destination = end_stop.value
            if not origin or not destination or origin == destination:
                ui.notify('Bitte wähle unterschiedliche Start- und Endhaltestellen.', type='warning')
                return
            selected_type = 'route'
            selected_data = [origin, destination]
        else:
            station = station_stop.value
            if not station:
                ui.notify('Bitte wähle eine Haltestelle aus.', type='warning')
                return
            selected_type = 'station'
            selected_data = [station]

        included_direction_ids = [
            direction_id for direction_id, checkbox in line_checkboxes.items() if checkbox.value
        ]
        if not included_direction_ids:
            ui.notify('Bitte lasse mindestens eine passende Linie ausgewählt.', type='warning')
            return

        start_time = (time_from.value or '').strip()
        end_time = (time_to.value or '').strip()
        if bool(start_time) != bool(end_time):
            ui.notify('Bitte gib beide Uhrzeiten für den Zeitfilter ein.', type='warning')
            return

        on_search(query(
            type=selected_type,
            data=selected_data,
            included_direction_ids=included_direction_ids,
            limit_by_time=(start_time, end_time) if start_time and end_time else None,
            limit_by_weekday=weekday.value,
        ))

    search_mode = ui.select(
        {'route': 'Strecke', 'station': 'Station'},
        value='route',
        label='Suchmodus',
        on_change=lambda _: change_search_mode(),
    ).classes('mb-2 w-full max-w-xs')

    with ui.row().classes('flex flex-nowrap items-center gap-2 w-full mb-2') as route_fields:
        start_stop = ui.select(
            stops, label='Start', with_input=True, clearable=True,
            on_change=lambda _: update_line_choices(),
        ).classes('min-w-0 flex-1')
        end_stop = ui.select(
            stops, label='Ziel', with_input=True, clearable=True,
            on_change=lambda _: update_line_choices(),
        ).classes('min-w-0 flex-1')
        ui.button('Suchen', on_click=submit_search).props('unelevated').classes(
            'shrink-0 rounded-lg bg-sky-200 px-5 py-3 font-bold text-slate-800 shadow-md hover:bg-sky-300'
        )

    with ui.row().classes('flex flex-nowrap items-center gap-2 w-full mb-2') as station_fields:
        station_stop = ui.select(
            stops, label='Haltestelle', with_input=True, clearable=True,
            on_change=lambda _: update_line_choices(),
        ).classes('min-w-0 flex-1')
        ui.button('Suchen', on_click=submit_search).props('unelevated').classes(
            'shrink-0 rounded-lg bg-sky-200 px-5 py-3 font-bold text-slate-800 shadow-md hover:bg-sky-300'
        )
    station_fields.set_visibility(False)
    # Zeit- und Tagesfilter gelten unabhängig davon, ob nach Strecke oder Station gesucht wird.
    with ui.expansion('Weitere Filter', icon='tune').classes('mt-3 w-full'):
        with ui.element('div').classes('grid w-full grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3'):
            time_from = ui.input('Uhrzeit ab').props('type=time')
            time_to = ui.input('Uhrzeit bis').props('type=time')
            weekday = ui.select(
                {
                    None: 'Alle Wochentage',
                    0: 'Montag',
                    1: 'Dienstag',
                    2: 'Mittwoch',
                    3: 'Donnerstag',
                    4: 'Freitag',
                    5: 'Samstag',
                    6: 'Sonntag',
                },
                value=None,
                label='Wochentag',
            )
            train_type = ui.input('Zuggattung', placeholder='z. B. RE, RB oder S')
            filter_for_direction_checkbox = ui.checkbox(
                'Richtung der Linie berücksichtigen',
                value=True,
            )
            ui.button(
                'Filter anwenden',
                icon='refresh',
                on_click=update_line_choices,
            ).props('unelevated').classes(
                'rounded-lg bg-sky-200 px-4 py-2 font-semibold text-slate-800 hover:bg-sky-300'
            )

    #linien (nach denen man ggf. filtern kann)
    line_choices = ui.column().classes('mb-3 w-full')
    line_choices.set_visibility(False)
