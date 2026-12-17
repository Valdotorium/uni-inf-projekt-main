from nicegui import ui


#overall ui theme
ui.query('body').style('font-family: Segoe UI, sans-serif; color: #BBBBDD;') #change default text font and color
ui.query('body').style('background-color: #000025') #page background color
ui.colors(primary = "#BBBBDD", secondary = "#AAAAAA", accent = "#CCCCCC", positive = "#AACCAA", negative="#CCAAAA") #title label
# Title

#Neue Zeile (Titel) in Layout erstellen
with ui.row().classes('items-center justify-center w-full h-10'):
    #Dicker Text in Größe 2XL mit Strikethrough, zentriert
    #für Style definitionen siehe Tailwind CSS Classes
    ui.label('FAELLT HEUTE LEIDER AUS').classes('text-2xl font-bold line-through')

#Neue Zeile (Inhalt) in Layout erstellen
with ui.row(wrap=False).classes('items-stretch w-full gap-auto'):
    #Spalte in Zeile, 4/9 der Breite, volle Höhe, Inhalt zentriert
    with ui.column().classes('items-center justify-center w-4/9 h-full '):
        with ui.card().classes('w-auto flex items-center justify-center rounded-auto bg-[#333344]'):
            ui.label('Bitte entschuldigen Sie die Unannehmlichkeiten.').classes('text-lg font-semibold text-center')
    #Spalte in Zeile, 4/9 der Breite, volle Höhe, Inhalt zentriert
    with ui.column().classes('items-center justify-center w-4/9 h-full'):
        with ui.card().classes('w-auto flex items-center justify-center rounded-auto bg-[#333344]'):
            ui.label('Wir arbeiten daran, das Problem zu beheben.').classes('text-lg font-semibold text-center')


ui.run(native = True)