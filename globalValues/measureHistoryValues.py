"""values of the history of the measures: temperature, humidity, power... kept for draw their curves"""
# duration (in seconds) between two looks at the sensors
MEASURE_MONITOR_INTERVAL = 60.0

# duration (in seconds) between two writings: the measures wait in the memory of the program, the memory card of a Raspberry Pi does not like the small writings
MEASURE_HISTORY_SAVE_INTERVAL = 900.0

# duration (in seconds) between two cleanings of the old measures
MEASURE_HISTORY_CLEAN_INTERVAL = 86400.0

# a point of a history gathers the measures of 5 minutes, and the old ones are gathered again by hour
MEASURE_HISTORY_POINT_DURATION = 300
MEASURE_HISTORY_LONG_POINT_DURATION = 3600

# durations (in seconds) during which the points are kept: 31 days for the ones of 5 minutes, 2 years for the ones of one hour
MEASURE_HISTORY_KEPT_DURATION = 31 * 86400
MEASURE_HISTORY_LONG_KEPT_DURATION = 731 * 86400

# durations (in seconds) of a point for show a history, and maximum number of points wanted: a screen can not show more of them
MEASURE_HISTORY_SHOWN_DURATIONS = [300, 900, 1800, 3600, 7200, 14400, 21600, 43200, 86400]
MEASURE_HISTORY_MAX_SHOWN_POINTS = 400

# maximum number of points which wait in the memory if they can not be written: the oldest ones are then forgotten
MEASURE_HISTORY_MAX_WAITING_POINTS = 20000

# number of decimals of the points
MEASURE_HISTORY_DECIMALS = 3

# maximum number of characters of the type, of the unit, of the source and of the place of a history
MAX_MEASURE_HISTORY_TEXT_LENGTH = 100

# a point missing between two others is normal, more missing points make a hole in the curve: limit in number of points
MEASURE_HISTORY_HOLE_LIMIT = 2

# folder of the history in the folder .senna of the user
MEASURE_HISTORY_FOLDER_NAME = "measures"
MEASURE_HISTORY_FILE_NAME = "measures.db"
MEASURE_HISTORY_LOG_FILE_NAME = "measures.log"

# curve: maximum number of horizontal lines and of dates, thickness of the line, size of a lonely point and of the chosen point, in pixels
CURVE_MAX_LINES = 6
CURVE_MAX_DATES = 7
CURVE_LINE_WIDTH = 2.5
CURVE_POINT_SIZE = 5
CURVE_CHOSEN_POINT_SIZE = 12

# opacity (0 to 100) of the area between the smallest and the biggest measures of each point
CURVE_AREA_OPACITY = 22

# card of a history: periods proposed (duration in seconds), the first one is chosen at the beginning
MEASURE_HISTORY_PERIODS = [
    {"value": 86400, "name": "24 h"},
    {"value": 7 * 86400, "name": "7 jours"},
    {"value": 30 * 86400, "name": "30 jours"},
    {"value": 365 * 86400, "name": "1 an"}
]

# sizes of the card in pixels: a row, smallest width of a column, and number of rows of the curve
MEASURE_HISTORY_CARD_ROW_HEIGHT = 40
MEASURE_HISTORY_CARD_COLUMN_WIDTH = 150
MEASURE_HISTORY_CARD_CURVE_ROWS = 6

# duration (in seconds) between two readings of the history by a card which is shown
MEASURE_HISTORY_CARD_INTERVAL = 60.0

# texts shown to the user, a daughter of MeasureHistoryCard can change them with get_text
MEASURE_HISTORY_TEXTS = {
    "average": "Moyenne : {}",
    "last": "Derni\u00e8re : {}",
    "maximum": "Maximum : {}",
    "minimum": "Minimum : {}",
    "namedTitle": "Historique : {}",
    "noHistory": "Aucune mesure pour le moment",
    "noMeasure": "Aucune mesure sur cette p\u00e9riode",
    "notAvailable": "L'historique ne peut pas \u00eatre lu",
    "title": "Historique",
    "unknown": "-"
}

# types of measures written by the core and their text for the user: the other ones are shown as they are
MEASURE_HISTORY_WORDS = {
    "temperature": "Temp\u00e9rature",
    "humidity": "Humidit\u00e9",
    "luminosity": "Lumi\u00e8re",
    "pressure": "Pression",
    "power": "Puissance",
    "energy": "\u00c9nergie",
    "airQuality": "Qualit\u00e9 de l'air"
}
