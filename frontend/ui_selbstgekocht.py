from nicegui import ui

import frontend.ui_components_selbstgekocht as ui_components_selbstgekocht
from frontend.ui_copilot import show_search


"""In dieser Datei wird das Frontend ausgeführt und alle relevanten Funktionen gerufen"""

"""importiere query Klasse aus classes.py: Diese ist die "Struktur" für die Übermittlung von Abfragen an den Analyseteil."""
from classes import query

"""importiere Catalog Klasse: diese liest die "Katalogdateien" die alle bahnhöfe und linien enthalten ein"""
from read_catalog_data import Catalog

"""importiere chart_card Funktion: Diese erstellt ein NiceGUI-Card Element, in dem ein ECharts Diagramm angezeigt wird
Enthält Diagramme verschiedenen typs"""
from charts import chart_card

"""importiere vorgebaute UI Komponenten, wie z.B. die Kennzahlenkarten"""
import frontend.ui_components_selbstgekocht as components


#example routes ffor testing search, to be removed later.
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


#"column" that stores the most page contents
with ui.column().classes('mx-auto w-full max-w-7xl px-5 pb-12 pt-10 md:px-8 md:pt-14'):

    #page header and title, with description
    components.header()

    #page title, displayed in page "body"
    components.title()

    #TBA
    #components.search_input()

    #TBA
    #components.search_results()
    
    components.footer()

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