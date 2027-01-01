"""graphic values"""
# size of a window if nothing is asked, in pixels: it is reduced on a small screen
GRAPHIC_WINDOW_WIDTH = 1280
GRAPHIC_WINDOW_HEIGHT = 800

# biggest size and position accepted for a drawing, in pixels
MAX_GRAPHIC_SIZE = 1000000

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
