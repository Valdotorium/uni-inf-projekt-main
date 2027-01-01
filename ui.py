from nicegui import ui
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location

"""In dieser Datei wird das Frontend ausgeführt und alle relevanten Funktionen gerufen"""

"""Importieren der benötigten Funktionen und Klassen aus anderen Dateien"""
import frontend.ui_components as components


"""importiere read_catalog_data Funktion: Diese liest die Katalogdateien ein und erstellt eine Liste aller Linien und Bahnhöfe"""
from frontend.read_catalog_data import createLists

"""importiere chart_card Funktion: Diese erstellt ein NiceGUI-Card Element, in dem ein ECharts Diagramm angezeigt wird
Enthält Diagramme verschiedenen typs"""
from frontend.charts import chart_card


# Das Verzeichnis mit Bindestrich kann nicht als normales Python-Paket importiert werden.
analysis_path = Path(__file__).resolve().parent / 'delay-analysis' / 'analysis.py'
analysis_spec = spec_from_file_location('delay_analysis', analysis_path)
if analysis_spec is None or analysis_spec.loader is None:
    raise ImportError(f'Analysemodul konnte nicht geladen werden: {analysis_path}')
analysis_module = module_from_spec(analysis_spec)
analysis_spec.loader.exec_module(analysis_module)
analyse_data = analysis_module.analyse_data


def handle_search(search_query: components.query) -> None:
    """Übergibt die im GUI erzeugte Anfrage an die Analysefunktion."""
    try:
        analyse_data(search_query)
    except NotImplementedError as error:
        ui.notify(str(error), type='warning')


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

</style>
""")
def setup_ui():
    """Setzt das UI auf, indem die Katalogdateien gelesen werden und die Suchfunktionalität initialisiert wird."""
    # Dateipfade festlegen
    station_path = Path("./catalogs/station_catalog.parquet")
    line_path = Path("./catalogs/line_catalog.parquet")

    print("Erstelle Listen aller Linien und Bahnhöfe aus den Katalogdateien...")

    # Erstelle Listen aller Linien und Bahnhöfe aus den Katalogdateien
    stations, lines = createLists(station_path, line_path)

    print(f"Es wurden {len(lines)} Linien und {len(stations)} Bahnhöfe aus den Katalogdateien erstellt.")

    return stations, lines


with ui.column().classes('mx-auto w-full max-w-7xl px-5 pb-12 pt-10 md:px-8 md:pt-14'):

    stations, lines = setup_ui()

    #page header and title, with description
    components.header()

    #page title, displayed in page "body"
    components.title()

    #search input fields and button, handling search functionalities
    components.search_input(lines, stations, handle_search)

    #TBA
    #components.search_results()
    
    #TBA
    #components.footer()

    results = ui.column().classes('mt-10 w-full')
    with results:
        with ui.card().classes('dashboard-card w-full px-6 py-10 text-center'):
            ui.icon('query_stats', size='36px').classes('mx-auto text-[#9aa6ba]')
            ui.label('Deine Streckenanalyse wartet').classes('mt-3 text-lg font-semibold')
            ui.label('Gib oben eine Strecke oder Station ein, um die Verspätungsmuster zu entdecken.').classes(
                'muted mt-1 text-sm'
            )
            
if __name__ in {"__main__", "__mp_main__"}:
    ui.run(title='FälltHeuteLeiderAus', favicon='🚆', native=True)