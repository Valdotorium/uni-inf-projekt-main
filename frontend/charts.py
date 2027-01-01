from collections.abc import Mapping, Sequence
from typing import Any, Literal

from nicegui import ui


ChartType = Literal['bar', 'line', 'pie']
ChartData = Sequence[float] | Sequence[Mapping[str, str | float]]


def build_chart_options(
    chart_type: ChartType,
    data: ChartData,
    *,
    categories: Sequence[str] | None = None,
    color: str | Sequence[str] | None = None,
    options: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Erzeugt das ECharts-Konfigurationsobjekt für einen unterstützten Diagrammtyp.

    Für Balken- und Liniendiagramme enthält ``data`` Zahlen und ``categories``
    die zugehörigen Beschriftungen. Für ein Tortendiagramm besteht ``data`` aus
    Einträgen mit ``name`` und ``value``. Über ``options`` lassen sich ECharts-
    Einstellungen auf oberster Ebene ergänzen oder ersetzen.

    Raises:
        ValueError: Wenn Kategorien fehlen, nicht zur Datenlänge passen oder
            der Diagrammtyp Kategorien nicht verwendet.
        TypeError: Wenn die Daten nicht zum gewählten Diagrammtyp passen.
    """
    if chart_type in ('bar', 'line'):
        if categories is None:
            raise ValueError(f'categories are required for a {chart_type} chart')
        if len(categories) != len(data):
            raise ValueError('categories and data must have the same length')
        if any(not isinstance(value, (int, float)) for value in data):
            raise TypeError(f'{chart_type} chart data must contain only numbers')

        series: dict[str, Any] = {
            'name': 'Ø Verspätung',
            'type': chart_type,
            'data': list(data),
            'smooth': chart_type == 'line',
            'symbol': 'circle',
            'symbolSize': 7,
            'itemStyle': {'color': color or '#365CF5', 'borderRadius': [5, 5, 0, 0]},
        }
        if chart_type == 'line':
            series['areaStyle'] = {'color': 'rgba(54, 92, 245, .08)'}

        chart_options: dict[str, Any] = {
            'tooltip': {'trigger': 'axis'},
            'grid': {'left': 38, 'right': 16, 'top': 20, 'bottom': 28},
            'xAxis': {
                'type': 'category',
                'data': list(categories),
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
    elif chart_type == 'pie':
        if categories is not None:
            raise ValueError('categories are not used for a pie chart')
        if any(
            not isinstance(item, Mapping)
            or not isinstance(item.get('name'), str)
            or not isinstance(item.get('value'), (int, float))
            for item in data
        ):
            raise TypeError('pie chart data must contain name/value mappings')

        pie_series: dict[str, Any] = {
            'type': 'pie',
            'radius': ['42%', '72%'],
            'data': [dict(item) for item in data],
            'itemStyle': {'borderRadius': 6, 'borderColor': '#fff', 'borderWidth': 2},
            'label': {'color': '#64748B'},
        }
        if isinstance(color, str):
            pie_series['itemStyle']['color'] = color
        elif color is not None:
            pie_series['color'] = list(color)
        chart_options = {
            'tooltip': {'trigger': 'item'},
            'legend': {'bottom': 0, 'textStyle': {'color': '#73809a'}},
            'series': [pie_series],
        }
    else:
        raise ValueError(f'unsupported chart type: {chart_type}')

    if options:
        chart_options.update(options)
    return chart_options


def chart_card(
    title: str,
    subtitle: str,
    chart_type: ChartType,
    data: ChartData,
    *,
    categories: Sequence[str] | None = None,
    color: str | Sequence[str] | None = None,
    card_classes: str = 'col-span-1 p-5',
    chart_classes: str = 'mt-3 h-56 w-full',
    options: Mapping[str, Any] | None = None,
) -> None:
    """Baut eine beschriftete Karte mit einem ECharts-Diagramm.

    ``card_classes`` steuert das Layout der Karte, etwa ihre Spaltenbreite im
    Dashboard-Raster. ``chart_classes`` bestimmt Größe und Abstand des Diagramms.
    Die Daten und Diagrammoptionen werden an ``build_chart_options`` übergeben.
    """
    with ui.card().classes(f'dashboard-card {card_classes}'):
        ui.label(title).classes('text-base font-semibold')
        ui.label(subtitle).classes('muted mt-1 text-sm')
        ui.echart(
            build_chart_options(
                chart_type,
                data,
                categories=categories,
                color=color,
                options=options,
            )
        ).classes(chart_classes)
