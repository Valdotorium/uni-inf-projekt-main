from nicegui import ui
"""
Hier werden wiederverwendbare UI-Komponenten fürs Frontend definiert,
wie etwa Karten mit Diagrammen, die in mehreren Ansichten verwendet werden können.,
die Struktur der Ergebnissdarstellung
"""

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

    with ui.row().classes('items-center justify-between p-4 m-0 font-bold bg-sky-200 w-full rounded-lg shadow-md mb-10'):
        with ui.row().classes('items-center gap-3'):
            ui.icon('train', size='20px').classes('text-[#9aa6ba]')
            ui.label('FÄLLTHEUTELEIDERAUS')
        with ui.row().classes('items-center gap-3'):
            ui.link('GitHub', 'https://github.com/Valdotorium/uni-inf-projekt-main').classes('text-sm text-[#9aa6ba] hover:text-[#172033] no-underline')
