"""graphic values"""
# size of a window if nothing is asked, in pixels: it is reduced on a small screen
GRAPHIC_WINDOW_WIDTH = 1280
GRAPHIC_WINDOW_HEIGHT = 800

# biggest size and position accepted for a drawing, in pixels
MAX_GRAPHIC_SIZE = 1000000

# extension of the vector pictures: they take the color of the element, and stay precise with all the sizes
GRAPHIC_VECTOR_EXTENSION = ".svg"

# folder of the icons of senna, next to the graphic classes
GRAPHIC_ICONS_FOLDER_NAME = "icons"

# places of a text in its area
GRAPHIC_ALIGNMENTS = ["left", "center", "right"]

# size in degrees of the line of a round gauge (open at the bottom), and of a complete circle
GRAPHIC_GAUGE_ANGLE = 270
GRAPHIC_FULL_CIRCLE = 360

# opacity (0 to 100) of each of the rectangles which make a soft shadow
GRAPHIC_SHADOW_OPACITY = 6

# maximum number of characters of a text written by the user in a field
GRAPHIC_TEXT_MAX_LENGTH = 1000

# opacity (0 to 100) of an element that the user can not touch
GRAPHIC_DISABLED_OPACITY = 40

# value of partRadius for use the rounded corners of the theme
GRAPHIC_THEME_RADIUS = -1

# sizes of the elements, in pixels
GRAPHIC_SHADOW_SIZE = 8
GRAPHIC_CORNER_SIZE = 16
GRAPHIC_LINE_HEIGHT = 28
GRAPHIC_BUTTON_RADIUS = 14
GRAPHIC_SWITCH_HEIGHT = 28
GRAPHIC_BANNER_HEIGHT = 90
GRAPHIC_HANDLE_SIZE = 24
GRAPHIC_LIGHT_SIZE = 12
GRAPHIC_FIELD_MARGIN = 12

# thin bar on the side of a window, and smallest icon of a grid, in pixels
GRAPHIC_SIDE_BAR_WIDTH = 56
GRAPHIC_ICON_SIZE = 110

# button which hides the side bar: its name, which can not be the name of a page, and its icon
GRAPHIC_MENU_NAME = "sideBarMenu"
GRAPHIC_MENU_ICON = "\u2261"

# task bar: its width, size of its buttons and space between them, in pixels
GRAPHIC_TASK_BAR_WIDTH = 76
GRAPHIC_TASK_BAR_BUTTON_SIZE = 52
GRAPHIC_TASK_BAR_SPACE = 10

# sides of the window where the task bar can be, and places of a page in the bar: before the shortcuts, just after them, or at the end
GRAPHIC_TASK_BAR_SIDES = ["left", "bottom"]
GRAPHIC_TASK_BAR_PLACES = ["start", "middle", "end"]

# places of the group of the pages and of the shortcuts in the bar: left, center or right (top, center or bottom if the bar is on the side)
GRAPHIC_TASK_BAR_ALIGNMENTS = ["start", "center", "end"]

# beginning of the name of the buttons of the shortcuts in the task bar: a page can have the same name as a shortcut
GRAPHIC_SHORTCUT_PREFIX = "shortcut:"

# blurred picture of a locked window: number of times that it is divided by two (and limit of this number), and opacity (0 to 100) of the dark color above it
GRAPHIC_BLUR_STRENGTH = 5
GRAPHIC_BLUR_MAX_STRENGTH = 10
GRAPHIC_BLUR_DARK_OPACITY = 45

# card of a locked window, size in pixels
GRAPHIC_LOCK_CARD_WIDTH = 380
GRAPHIC_LOCK_CARD_HEIGHT = 330
GRAPHIC_LOCK_ICON_SIZE = 72

# size in pixels of the same card with the digits of the PIN code
GRAPHIC_LOCK_PIN_CARD_WIDTH = 420
GRAPHIC_LOCK_PIN_CARD_HEIGHT = 560

# duration in seconds between two checks of the activity of the user, for the applications which lock themselves
GRAPHIC_LOCK_CHECK_INTERVAL = 1

# texts of a locked window, a daughter of GraphicApplication can change them with get_lock_text
GRAPHIC_LOCK_TEXTS = {
    "checking": "V\u00e9rification...",
    "childHours": "Ce n'est pas l'heure, \u00e0 bient\u00f4t !",
    "childTime": "Ton temps d'\u00e9cran est fini pour aujourd'hui",
    "expired": "Ta session est termin\u00e9e, \u00e9cris ton mot de passe",
    "leave": "Changer d'utilisateur",
    "locked": "Session verrouill\u00e9e",
    "password": "Mot de passe",
    "pin": "Code PIN",
    "pinBlocked": "Trop d'erreurs : \u00e9cris ton mot de passe",
    "pinRefused": "Code PIN refus\u00e9",
    "pinUnavailable": "\u00c9cris ton mot de passe",
    "paused": "Trop d'erreurs : attends {} secondes",
    "refused": "Mot de passe refus\u00e9",
    "unavailable": "Les comptes ne r\u00e9pondent pas, r\u00e9essaie",
    "unlock": "D\u00e9verrouiller",
    "usePassword": "Mot de passe",
    "usePin": "Code PIN"
}

# limits of the scale of the elements: the size of the window compared to GRAPHIC_WINDOW_WIDTH and GRAPHIC_WINDOW_HEIGHT
GRAPHIC_MINIMUM_SCALE = 0.85
GRAPHIC_MAXIMUM_SCALE = 3

# smallest column and row of a window, in pixels: under it, fewer columns, then the finger scrolls the content
GRAPHIC_COLUMN_WIDTH = 250
GRAPHIC_ROW_HEIGHT = 190

# size under which a round gauge uses smaller letters
GRAPHIC_SMALL_GAUGE_SIZE = 130

# folder of the mods of an application with a window, in its data folder
GRAPHIC_MODS_FOLDER_NAME = "mods"

# theme chosen by the user for all the applications, in the folder .senna of the user
GRAPHIC_THEME_FILE_NAME = "graphicTheme.json"

# maximum number of columns of a container
GRAPHIC_MAX_COLUMNS = 50

# levels of an alert, each one has its color in the theme
GRAPHIC_ALERT_LEVELS = ["good", "warning", "error"]

# code given when the windows can not be shown
GRAPHIC_FAILURE_CODE = 1

# name of the container received from an application, in the card of its widget
GRAPHIC_WIDGET_NAME = "applicationWidget"

# maximum number of containers one in the other in a widget: a received description is never read without end
GRAPHIC_WIDGET_MAX_DEPTH = 10

# duration (in seconds) after a touch during which the values received from the application wait: they are older than the finger
GRAPHIC_WIDGET_TOUCH_PAUSE = 0.6

# palette of colors: color chosen at the beginning, ready colors under the wheel, and maximum number of ready colors
GRAPHIC_PICKER_COLOR = "#ffffff"
GRAPHIC_PICKER_COLORS = ["#ffffff", "#ffd6a0", "#ff8800", "#ff0000", "#ff00aa", "#8000ff", "#0044ff", "#00c8ff", "#00ff66", "#ffee00"]
GRAPHIC_PICKER_MAX_COLORS = 50

# size of the line and of the ready colors of a palette, space between them, and thickness of the circle around the chosen color, in pixels
GRAPHIC_PICKER_LINE_SIZE = 32
GRAPHIC_PICKER_SPACE = 12
GRAPHIC_PICKER_RING_SIZE = 3

# border of the circle which shows the chosen color: white, or dark around a color lighter than the limit (from 0 to 1)
GRAPHIC_PICKER_BORDER_COLOR = "#ffffff"
GRAPHIC_PICKER_DARK_BORDER_COLOR = "#14171c"
GRAPHIC_PICKER_LIGHT_LIMIT = 0.75

# list of choices: height of a choice, smallest width of a choice and space between them, in pixels, and maximum number of choices
GRAPHIC_CHOICE_HEIGHT = 40
GRAPHIC_CHOICE_WIDTH = 130
GRAPHIC_CHOICE_SPACE = 8
GRAPHIC_CHOICE_MAX_COUNT = 500

# calendar: number of days of a week, and of weeks always drawn (some months are on six weeks)
GRAPHIC_CALENDAR_DAYS = 7
GRAPHIC_CALENDAR_WEEKS = 6

# panel which comes from the top of the window: size of its handle, maximum part (from 0 to 1) of the window taken by it, smallest width of one of its columns
GRAPHIC_TOP_HANDLE_WIDTH = 150
GRAPHIC_TOP_HANDLE_HEIGHT = 16
GRAPHIC_TOP_PANEL_MAXIMUM_HEIGHT = 0.88
GRAPHIC_TOP_PANEL_COLUMN_WIDTH = 300
GRAPHIC_TOP_PANEL_WIDTH = 900
# the sections are a little higher than what they need: more place for the finger
GRAPHIC_TOP_PANEL_SECTIONS_SCALE = 1.2
# precision of the height of a section
GRAPHIC_TOP_PANEL_ROW_HEIGHT = 20
# strip under the sections: the finger takes it for close the panel
GRAPHIC_TOP_PANEL_GRIP = 30
# opacity (from 0 to 100) of the black above the window, and duration (in seconds) of the movement
GRAPHIC_TOP_PANEL_DARK_OPACITY = 50
GRAPHIC_TOP_PANEL_DURATION = 0.22
# part (from 0 to 1) of the panel which must stay visible when the finger leaves it: under it, the panel closes
GRAPHIC_TOP_PANEL_CLOSING_PART = 0.8

# card of an opened window (see WindowCard), in pixels: margin, height of the line of the name
GRAPHIC_WINDOW_CARD_MARGIN = 12
GRAPHIC_WINDOW_CARD_TITLE_HEIGHT = 48
# part (from 0 to 1) of the height of the card that the finger must push up for close the window, and duration (in seconds) of the movement
GRAPHIC_WINDOW_CARD_CLOSING_PART = 0.3
GRAPHIC_WINDOW_CARD_DURATION = 0.18
# values received by the changeMethod of the card
WINDOW_CARD_OPEN = "open"
WINDOW_CARD_CLOSE = "close"
