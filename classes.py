class result:
    def __init__(self, type, data):
        self.type = type # "bar_chart" | "line_chart" | "line_progression" | "table" | "text"
        self.data = data

class query:
    def __init__(self, type, data, limit_by_line, limit_by_time, limit_by_weekday, limit_by_traintype, limit_by_station):
        self.type = type #"route" | "station"
        self.data = data #Liste mit entweder einem oder zwei Strings, die die Haltestellen festlegen
        self.limit_by_line = limit_by_line # None | str: Linie nach der gefiltert wird
        self.limit_by_time = limit_by_time # None | tuple[str, str]: Zwei Uhrzeiten nach denen gefilter wird 
        self.limit_by_weekday = limit_by_weekday #None | int: Nummer des Wochentags, nach dem gefiltert wird 
        self.limit_by_traintype = limit_by_traintype #None | str: Typ des Zuges, nach dem gefiltert wird
        self.limit_by_station = limit_by_station #None | str: Name der Haltestelle, nach der gefiltert wird
#Übermittlung an Analyseteil z.B.: query("route", ["Aalen Hbf", "Stuttgart Hbf"], "RE1", ("08:00", "10:00"), 1)
