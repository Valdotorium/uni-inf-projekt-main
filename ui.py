from nicegui import ui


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
    ui.notify(f'{name} – kommt bald', type='info')


#define chart options for echart component, including tooltip, grid, xAxis, yAxis, and series properties. Returns a dictionary of options.
#echarts documentation: https://echarts.apache.org/en/option.html
def chart_options(
    categories: list[str],
    values: list[float],
    *,
    color: str = '#365CF5',
    chart_type: str = 'bar',
) -> dict:
    series: dict = {
        'name': 'Ø Verspätung',
        'type': chart_type,
        'data': values,
        'smooth': chart_type == 'line',
        'symbol': 'circle',
        'symbolSize': 7,
        'itemStyle': {'color': color, 'borderRadius': [5, 5, 0, 0]},
        'areaStyle': {'color': 'rgba(54, 92, 245, .08)'} if chart_type == 'line' else None,
    }
    return {
        'tooltip': {'trigger': 'axis'},
        'grid': {'left': 38, 'right': 16, 'top': 20, 'bottom': 28},
        'xAxis': {
            'type': 'category',
            'data': categories,
            'axisTick': {'show': False},
            'axisLine': {'lineStyle': {'color': '#e8edf5'}},
            'axisLabel': {'color': '#73809a'},
        },
        'yAxis': {
            'type': 'value',
            'name': 'Min.',
            'nameTextStyle': {'color': '#73809a'},
            'splitLine': {'lineStyle': {'color': '#edf1f7'}},
            'axisLabel': {'color': '#73809a'},
        },
        'series': [series],
    }


#DEFINE SINGLE COMPONENTS
def metric_card(label: str, value: str, detail: str, color: str) -> None:
    with ui.card().classes('dashboard-card col-span-1 p-5'):
        ui.label(label).classes('subheading')
        ui.label(value).classes('mt-3 text-3xl font-bold tracking-tight').style(f'color: {color}')
        ui.label(detail).classes('muted mt-1 text-sm')

#define chart card properties and styling
def chart_card(
    title: str,
    subtitle: str,
    categories: list[str],
    values: list[float],
    *,
    size: str,
    color: str = '#365CF5',
    chart_type: str = 'bar',
) -> None:
    with ui.card().classes(f'dashboard-card {size} p-5'):
        ui.label(title).classes('text-base font-semibold')
        ui.label(subtitle).classes('muted mt-1 text-sm')
        #create Chart using echart component with options defined in chart_options(). Displays within a ui.card type element.
        ui.echart(chart_options(categories, values, color=color, chart_type=chart_type)).classes('mt-3 h-56 w-full')

#DEFINE PAGE SECTIONS (like divs)

#all the analytics, composed of single components defined before
def render_results(query: str) -> None:
    results.clear()
    with results:
        ui.label('Ergebnisübersicht').classes('mb-1 text-xl font-bold')
        ui.label(f'Demo-Auswertung für „{query}“ · Beispieldaten zur Vorschau').classes('muted mb-5 text-sm')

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
                ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'],
                [6.8, 7.4, 6.1, 8.2, 11.2, 9.1, 7.5],
                size='lg:col-span-7',
            )
            chart_card(
                'Verspätung im Tagesverlauf',
                'Durchschnitt nach Abfahrtsstunde',
                ['6', '8', '10', '12', '14', '16', '18', '20', '22'],
                [4.1, 5.3, 5.7, 6.4, 7.8, 9.2, 11.5, 10.1, 7.2],
                size='lg:col-span-5',
                color='#15B8A6',
                chart_type='line',
            )
            chart_card(
                'Stationen mit den höchsten Verspätungen',
                'Ø Verspätung an ausgewählten Halten',
                ['Köln Hbf', 'Düsseldorf', 'Duisburg', 'Essen', 'Dortmund'],
                [12.4, 10.8, 9.6, 8.9, 7.7],
                size='lg:col-span-8',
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

selected_route: tuple[str, list[str]] | None = None

#TODO: DAS VERSTEHEN (nächste drei funktionen)
def suggestion_click_handler(line_name: str, stations: list[str]):
    def handle_click() -> None:
        select_route(line_name, stations)

    return handle_click



def update_search_suggestions() -> None:
    global selected_route
    selected_route = None
    query = (route_input.value or '').strip().casefold()
    route_suggestions.clear()
    if not query:
        route_suggestions.set_visibility(False)
        return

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
            for line_name, stations in matches:
                origin, destination = stations[0], stations[-1]
                with ui.button(
                    on_click=suggestion_click_handler(line_name, stations),
                ).props('flat no-caps').classes('w-full justify-start rounded-lg px-4 py-3'):
                    with ui.column().classes('items-start gap-0'):
                        ui.label(line_name).classes('font-semibold text-[#172033]')
                        ui.label(f'{origin} → {destination}').classes('text-xs text-[#64748B]')


def select_route(line_name: str, stations: list[str]) -> None:
    global selected_route
    selected_route = (line_name, stations)
    route_input.set_value(f'{line_name}: {stations[0]} → {stations[-1]}')
    route_suggestions.clear()
    route_suggestions.set_visibility(False)


def search_route() -> None:
    if selected_route is None:
        ui.notify('Bitte wähle zuerst eine Strecke aus den Vorschlägen aus.', type='warning')
        route_input.run_method('focus')
        return
    line_name, stations = selected_route
    render_results(f'{line_name}: {stations[0]} → {stations[-1]}')

#Nice Aesthetic page header
def show_page_header() -> None: 
    ui.label('FÄLLTHEUTELEIDERAUS').classes('subheading')
    ui.label('Verspätungen verstehen.').classes('mt-3 text-3xl font-bold tracking-tight md:text-5xl')
    ui.label('Finde heraus, wo und wann auf deiner Strecke Zeit verloren geht.').classes(
        'muted mt-3 text-base md:text-lg'
    )

#search text field that stores its input in an gloabl variable route_input, and calls search_route() when submitted.
def show_search() -> None:
    global route_input
    with ui.row().classes('mt-6 w-full gap-3'):
        route_input = ui.input(
            placeholder='Linie oder Station eingeben, z. B. S1 oder Karlsruhe',
            on_change=update_search_suggestions,
        ).props('autofocus').classes(
            'search-input w-full rounded-lg border-[#e8edf5] bg-white px-4 py-3 text-sm shadow-sm placeholder:text-[#64748B] focus:border-[#365CF5] focus:ring focus:ring-[#365CF5]/20'
        )
        ui.button('Suchen', on_click=search_route).props('unelevated').classes(
            'rounded-lg bg-[#365CF5] px-6 py-3 text-sm font-semibold text-white shadow-sm hover:bg-[#2c4acb]'
        )
    global route_suggestions
    route_suggestions = ui.column().classes('mt-2 w-full')
    route_suggestions.set_visibility(False)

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

    show_page_header()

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
