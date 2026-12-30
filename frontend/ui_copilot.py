from nicegui import ui

from charts import chart_card
from classes import query as Query


ui.colors(primary='#365CF5', secondary='#64748B', accent='#15B8A6')



example_routes = {
    "S1": [
        ["Hochstetten", "Linkenheim", "Neureut-Kirchfeld", "Mühlburger Tor", "Marktplatz", "Karlsruhe Hbf", "Albtalbahnhof", "Ettlingen", "Bad Herrenalb"],
        ["Herrenberg", "Böblingen", "Vaihingen", "Universität", "Schwabstraße", "Stuttgart Hbf", "Bad-Cannstatt", "Esslingen", "Kirchheim"],
    ],
    "S2": [
        ["Mörsch Bach West", "Rheinstetten", "Mühlburg", "Mühlburger Tor", "Marktplatz", "Durlacher Tor", "Durlach", "Kagsfeld", "Blankenloch", "Friedrichstal", "Spöck"],
        ["Filderstadt", "Flughafen/Messe", "Vaihingen", "Universität", "Schwabstraße", "Stuttgart Hbf", "Bad Cannstatt", "Waiblingen", "Endersbach", "Schorndorf"],
    ],
    "RE1": [
        ["Karlsruhe", "Pforzheim", "Vaihingen(Enz)", "Stuttgart Hbf", "Schorndorf", "Schwäbisch Gmünd", "Aalen", "Ellwangen", "Crailsheim"],
    ],
}
#define custom css styles for the application, such as dashboard-card styling
ui.add_head_html("""
<style>
    body {
        background: #f5f7fb;
        color: #172033;
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    .nicegui-content { padding: 0 !important; }
    .dashboard-card {
        background: white;
        border: 1px solid #e8edf5;
        border-radius: 18px;
        box-shadow: 0 8px 24px rgba(27, 44, 80, .045);
    }
    .muted { color: #73809a; }
    .subheading { color: #73809a; font-size: .72rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
    .search-input input { color: #172033 !important; }
</style>
""")
ui.query('body').classes('min-h-screen')


def show_placeholder(name: str) -> None:
    """Zeigt für noch nicht implementierte Navigationspunkte eine Info-Meldung."""
    ui.notify(f'{name} – kommt bald', type='info')


#DEFINE SINGLE COMPONENTS
def metric_card(label: str, value: str, detail: str, color: str) -> None:
    """Erstellt eine Kennzahlenkarte aus Titel, Wert, Zusatztext und Akzentfarbe."""
    with ui.card().classes('dashboard-card col-span-1 p-5'):
        ui.label(label).classes('subheading')
        ui.label(value).classes('mt-3 text-3xl font-bold tracking-tight').style(f'color: {color}')
        ui.label(detail).classes('muted mt-1 text-sm')

#DEFINE PAGE SECTIONS (like divs)

#all the analytics, composed of single components defined before
def render_results(search_query: Query) -> None:
    """Ersetzt den Ergebnisbereich durch das Dashboard für eine Query.

    Die Query bestimmt hier nur die angezeigte Strecke oder Station. Kennzahlen
    und Diagramme sind derzeit feste Beispieldaten und werden noch nicht anhand
    der Query-Filter berechnet.
    """
    results.clear()
    with results:
        if search_query.type == 'route':
            query_label = f'{search_query.data[0]} → {search_query.data[1]}'
        else:
            query_label = search_query.data[0]
        ui.label('Ergebnisübersicht').classes('mb-1 text-xl font-bold')
        ui.label(f'Demo-Auswertung für „{query_label}“ · Beispieldaten zur Vorschau').classes('muted mb-5 text-sm')

        #quick overview stats arranged into a grid, styling defined in metric_card()
        with ui.element('div').classes('grid w-full grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4'):
            metric_card('Ø Verspätung', '8,4 min', 'über alle erfassten Fahrten', '#365CF5')
            metric_card('Pünktlich', '72 %', 'Ankunft mit max. 5 Min. Verspätung', '#159A73')
            metric_card('Untersuchte Fahrten', '1.284', 'im ausgewählten Zeitraum', '#172033')
            metric_card('Größte Abweichung', 'Freitag', 'Ø 11,2 Minuten Verspätung', '#D97706')

        #single Chart cards for more detailed insight
        with ui.element('div').classes('mt-4 grid w-full grid-cols-1 gap-4 lg:grid-cols-12'):
            chart_card(
                'Verspätung nach Wochentag',
                'Durchschnittliche Ankunftsverspätung',
                'bar',
                [6.8, 7.4, 6.1, 8.2, 11.2, 9.1, 7.5],
                categories=['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'],
                card_classes='lg:col-span-7 p-5',
            )
            chart_card(
                'Verspätung im Tagesverlauf',
                'Durchschnitt nach Abfahrtsstunde',
                'line',
                [4.1, 5.3, 5.7, 6.4, 7.8, 9.2, 11.5, 10.1, 7.2],
                categories=['6', '8', '10', '12', '14', '16', '18', '20', '22'],
                card_classes='lg:col-span-5 p-5',
                color='#15B8A6',
            )
            chart_card(
                'Stationen mit den höchsten Verspätungen',
                'Ø Verspätung an ausgewählten Halten',
                'bar',
                [12.4, 10.8, 9.6, 8.9, 7.7],
                categories=['Köln Hbf', 'Düsseldorf', 'Duisburg', 'Essen', 'Dortmund'],
                card_classes='lg:col-span-8 p-5',
                color='#F28B50',
            )
            with ui.card().classes('dashboard-card lg:col-span-4 p-5'):
                ui.label('Auf einen Blick').classes('text-base font-semibold')
                ui.label('Zusammenfassung der Route').classes('muted mt-1 text-sm')
                with ui.column().classes('mt-5 w-full gap-4'):
                    for label, value in (
                        ('Häufigster Engpass', 'Köln Hbf'),
                        ('Ruhigster Zeitraum', 'vor 08:00 Uhr'),
                        ('Verspätungsrisiko', 'Mittel'),
                    ):
                        with ui.row().classes('w-full items-center justify-between border-b border-[#edf1f7] pb-3'):
                            ui.label(label).classes('muted text-sm')
                            ui.label(value).classes('text-sm font-semibold')

selected_search: tuple[str, list[str]] | None = None

def suggestion_click_handler(search_type: str, data: list[str], line_name: str | None = None):
    """Erzeugt den Klick-Callback für einen Vorschlag.

    Die Argumente werden im Closure gespeichert, damit jeder Vorschlagsknopf
    beim späteren Klick genau seine eigene Strecke oder Station auswählt.
    """
    def handle_click() -> None:
        """Übergibt die gespeicherten Vorschlagsdaten an die Auswahlfunktion."""
        select_search(search_type, data, line_name)

    return handle_click


def reset_search_selection() -> None:
    """Verwirft einen zuvor gewählten Vorschlag und leert das Suchfeld.

    Wird beim Wechsel zwischen Strecken- und Stationssuche aufgerufen, damit
    die alte Auswahl nicht versehentlich als neuer Suchauftrag verwendet wird.
    """
    global selected_search
    selected_search = None
    route_input.set_value('')


def update_search_suggestions() -> None:
    """Aktualisiert Vorschläge passend zum Text und gewählten Suchmodus.

    Die Suche ignoriert Groß-/Kleinschreibung. Bei Strecken werden Linienname
    und Haltestellen durchsucht; bei Stationen werden eindeutige Stationsnamen
    gesammelt und durchsucht. Eine bereits ausgewählte, unveränderte Eingabe
    bleibt ausgewählt, obwohl das programmatische Eintragen erneut ``on_change``
    auslösen kann.
    """
    global selected_search
    query = (route_input.value or '').strip().casefold()
    if selected_search and selected_search[0] == search_type_input.value:
        selected_data = selected_search[1]
        selected_label = (
            f'{selected_data[0]} → {selected_data[1]}'
            if selected_search[0] == 'route'
            else selected_data[0]
        )
        if query == selected_label.casefold():
            route_suggestions.clear()
            route_suggestions.set_visibility(False)
            return
    selected_search = None
    route_suggestions.clear()
    if not query:
        route_suggestions.set_visibility(False)
        return

    search_type = search_type_input.value
    if search_type == 'station':
        matches = [
            station
            for station in dict.fromkeys(
                station
                for routes in example_routes.values()
                for stations in routes
                for station in stations
            )
            if query in station.casefold()
        ]
    else:
        matches = [
            (line_name, stations)
            for line_name, routes in example_routes.items()
            for stations in routes
            if stations and query in ' '.join((line_name, *stations)).casefold()
        ]
    if not matches:
        route_suggestions.set_visibility(False)
        return

    route_suggestions.set_visibility(True)
    with route_suggestions:
        with ui.card().classes('dashboard-card w-full gap-0 p-2'):
            if search_type == 'station':
                for station in matches:
                    with ui.button(
                        on_click=suggestion_click_handler('station', [station]),
                    ).props('flat no-caps').classes('w-full justify-start rounded-lg px-4 py-3'):
                        ui.label(station).classes('font-semibold text-[#172033]')
            else:
                for line_name, stations in matches:
                    origin, destination = stations[0], stations[-1]
                    with ui.button(
                        on_click=suggestion_click_handler('route', [origin, destination], line_name),
                    ).props('flat no-caps').classes('w-full justify-start rounded-lg px-4 py-3'):
                        with ui.column().classes('items-start gap-0'):
                            ui.label(f'{line_name}: {origin} → {destination}').classes(
                                'font-semibold text-[#172033]'
                            )
                            ui.label(f'{len(stations)} Haltestellen').classes('text-xs text-[#64748B]')


def select_search(search_type: str, data: list[str], line_name: str | None = None) -> None:
    """Speichert den angeklickten Vorschlag und füllt das Suchfeld damit.

    Bei einer Strecke enthält ``data`` Start und Ziel; ``line_name`` wird in
    den Linienfilter übernommen. Bei einer Station enthält ``data`` genau
    einen Stationsnamen. Danach wird die Vorschlagsliste geschlossen.
    """
    global selected_search
    selected_search = (search_type, data)
    if search_type == 'route':
        route_input.set_value(f'{data[0]} → {data[1]}')
        line_filter_input.set_value(line_name)
    else:
        route_input.set_value(data[0])
    route_suggestions.clear()
    route_suggestions.set_visibility(False)


def search_route() -> None:
    """Prüft die Eingaben, erstellt ein Query-Objekt und zeigt das Ergebnis.

    Eine gültige Vorschlagsauswahl ist erforderlich. Der Zeitfilter ist nur
    gültig, wenn Start- und Endzeit beide angegeben oder beide leer sind.
    Optionale Filter werden als ``None`` gespeichert, wenn sie leer sind.
    """
    if selected_search is None or selected_search[0] != search_type_input.value:
        ui.notify('Bitte wähle zuerst ein Suchergebnis aus den Vorschlägen aus.', type='warning')
        route_input.run_method('focus')
        return

    start_time = (time_from_input.value or '').strip()
    end_time = (time_to_input.value or '').strip()
    if bool(start_time) != bool(end_time):
        ui.notify('Bitte gib beide Uhrzeiten für den Zeitfilter ein.', type='warning')
        return

    search_type, data = selected_search
    search_query = Query(
        type=search_type,
        data=data,
        limit_by_line=(line_filter_input.value or '').strip() or None,
        limit_by_time=(start_time, end_time) if start_time and end_time else None,
        limit_by_weekday=weekday_filter_input.value,
        limit_by_traintype=(train_type_filter_input.value or '').strip() or None,
        limit_by_station=(station_filter_input.value or '').strip() or None,
    )
    render_results(search_query)

#Nice Aesthetic page header
def header() -> None: 
    """Zeichnet die Einleitung der Seite mit Haupttitel und Kurzbeschreibung."""
    ui.label('FÄLLTHEUTELEIDERAUS').classes('subheading')
    ui.label('Verspätungen verstehen.').classes('mt-3 text-3xl font-bold tracking-tight md:text-5xl')
    ui.label('Finde heraus, wo und wann auf deiner Strecke Zeit verloren geht.').classes(
        'muted mt-3 text-base md:text-lg'
    )

#search text field that stores its input in an gloabl variable route_input, and calls search_route() when submitted.
def show_search() -> None:
    """Erstellt Suche, Vorschlagsbereich und optionale Query-Filter.

    Die erzeugten NiceGUI-Elemente werden in Modulvariablen abgelegt, damit
    Callback-Funktionen später auf deren aktuelle Werte zugreifen können.
    Dropdown-Werte für die Wochentage sind Ganzzahlen von Montag (0) bis
    Sonntag (6), passend zum üblichen Python-Wochentagsschema.
    """
    global route_input, route_suggestions, search_type_input
    global line_filter_input, time_from_input, time_to_input
    global weekday_filter_input, train_type_filter_input, station_filter_input
    with ui.row().classes('mt-6 w-full gap-3'):
        search_type_input = ui.select(
            {'route': 'Strecke', 'station': 'Station'},
            value='route',
            label='Suche nach',
            on_change=lambda _: reset_search_selection(),
        ).classes('w-36 shrink-0')
        route_input = ui.input(
            placeholder='Linie oder Station eingeben, z. B. S1 oder Karlsruhe',
            on_change=update_search_suggestions,
        ).props('autofocus').classes(
            'search-input w-full rounded-lg border-[#e8edf5] bg-white px-4 py-3 text-sm shadow-sm placeholder:text-[#64748B] focus:border-[#365CF5] focus:ring focus:ring-[#365CF5]/20'
        )
        ui.button('Suchen', on_click=search_route).props('unelevated').classes(
            'rounded-lg bg-[#365CF5] px-6 py-3 text-sm font-semibold text-white shadow-sm hover:bg-[#2c4acb]'
        )
    route_suggestions = ui.column().classes('mt-2 w-full')
    route_suggestions.set_visibility(False)
    with ui.expansion('Filter', icon='tune').classes('mt-3 w-full'):
        with ui.element('div').classes('grid w-full grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3'):
            line_filter_input = ui.input('Linie', placeholder='z. B. S1 oder RE1')
            time_from_input = ui.input('Uhrzeit ab').props('type=time')
            time_to_input = ui.input('Uhrzeit bis').props('type=time')
            weekday_filter_input = ui.select(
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
            train_type_filter_input = ui.input('Zuggattung', placeholder='z. B. RE, RB oder S')
            station_filter_input = ui.input('Haltestelle-Filter', placeholder='Haltestellenname')

#show search suggestions below search input
#"bar" that stores the header and navigation buttons
with ui.header().classes('bg-white text-[#172033] shadow-sm'):
    with ui.row().classes('mx-auto w-full max-w-7xl items-center justify-between px-5 py-2 md:px-8'):
        with ui.row().classes('items-center gap-3'):
            ui.icon('train', size='28px').classes('text-[#365CF5]')
            ui.label('RailScope').classes('text-lg font-bold tracking-tight')
            ui.label('BETA').classes('rounded-full bg-[#eef2ff] px-2 py-1 text-[10px] font-bold tracking-wider text-[#365CF5]')
        with ui.row().classes('items-center gap-1'):
            for name in ('Daten', 'Methodik', 'Über uns'):
                ui.button(name, on_click=lambda n=name: show_placeholder(n)).props('flat').classes(
                    'text-sm text-[#64748B]'
                )

#"column" that stores the most page contents
with ui.column().classes('mx-auto w-full max-w-7xl px-5 pb-12 pt-10 md:px-8 md:pt-14'):

    header()

    show_search()

    results = ui.column().classes('mt-10 w-full')
    with results:
        with ui.card().classes('dashboard-card w-full px-6 py-10 text-center'):
            ui.icon('query_stats', size='36px').classes('mx-auto text-[#9aa6ba]')
            ui.label('Deine Streckenanalyse wartet').classes('mt-3 text-lg font-semibold')
            ui.label('Gib oben eine Strecke oder Station ein, um die Verspätungsmuster zu entdecken.').classes(
                'muted mt-1 text-sm'
            )


if __name__ in {'__main__', '__mp_main__'}:
    ui.run(title='FälltHeuteLeiderAus', favicon='🚆', native=True)
