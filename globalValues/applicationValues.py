"""application values"""
# file which describes an application, in its folder: name, version, author, description, startFile, startsWithSenna
APPLICATION_SHEET_FILE_NAME = "application.json"

# maximum size (in bytes) of the sheet of an application: 64 KB, a bigger file is not a sheet
MAX_APPLICATION_SHEET_SIZE = 65536

# values used when they are not written in the sheet
BASIC_APPLICATION_VERSION = "1.0.0"
BASIC_APPLICATION_START_FILE = "main.py"

# maximum number of characters of the name, of the version and of the author of an application, and of its description
MAX_APPLICATION_TEXT_LENGTH = 100
MAX_APPLICATION_DESCRIPTION_LENGTH = 1000

# folder where an application writes its own files (configuration, log...): it is the only one which can change without a new authorization
APPLICATION_DATA_FOLDER_NAME = "data"

# files written by senna in the data folder: log of the application, program in progress, request to stop
APPLICATION_LOG_FILE_NAME = "application.log"
APPLICATION_RUNNING_FILE_NAME = "application.running.json"
APPLICATION_STOP_FILE_NAME = "application.stop.json"

# folder of the programs started by senna itself, next to the folder globalValues (the programs started by the user are at the root of senna)
LAUNCHERS_FOLDER_NAME = "launchers"

# program of the folder launchers which starts the applications
APPLICATION_LAUNCHER_FILE_NAME = "applicationLauncher.py"

# folder of senna in the folder of the user, and file which keeps the applications authorized by the user
SENNA_USER_FOLDER_NAME = ".senna"
APPLICATION_AUTHORIZATIONS_FILE_NAME = "applicationAuthorizations.json"

# duration (in seconds) between two looks at the request to stop by an application
APPLICATION_STOP_CHECK_INTERVAL = 0.5

# states of an application
APPLICATION_STOPPED = "stopped"
APPLICATION_RUNNING = "running"
APPLICATION_CRASHED = "crashed"
APPLICATION_STATES = [APPLICATION_STOPPED, APPLICATION_RUNNING, APPLICATION_CRASHED]

# exit codes of the program of an application: normal end, crash, start refused (its files are not the authorized ones, or it is already in progress)
APPLICATION_SUCCESS_CODE = 0
APPLICATION_FAILURE_CODE = 1
APPLICATION_REFUSED_CODE = 2

# link between the widget of an application and the home page: file of the data folder which contains its port and its key
APPLICATION_WIDGET_FILE_NAME = "application.widget.json"

# the link never leaves the computer
WIDGET_ADDRESS = "127.0.0.1"
WIDGET_KEY_SIZE = 32

# only the user can read the file (windows: the folder of the user already protects it)
WIDGET_FILE_PERMISSIONS = 0o600

# maximum size (in bytes) of the description of a widget: 1 MB
MAX_WIDGET_MESSAGE_SIZE = 1048576

# durations in seconds: between two looks at the widget by the application, between two sendings of the touches of the user,
# between two searches of a stopped application, and maximum duration of the end of the link
WIDGET_REFRESH_INTERVAL = 0.1

# maximum number of home pages which show the same widget: the one of the screen, and those of the visitors in their browser
MAX_WIDGET_HOMES = 10
WIDGET_CHANGE_INTERVAL = 0.03
WIDGET_CONNECTION_INTERVAL = 0.5
WIDGET_STOP_TIMEOUT = 3

# window of an application, shown by the home page with the other opened ones: what the home page can ask by the link of the widget
WINDOW_ACTION_SHOW = "show"
WINDOW_ACTION_CLOSE = "close"
WINDOW_ACTION_PICTURE = "picture"
WINDOW_ACTIONS = [WINDOW_ACTION_SHOW, WINDOW_ACTION_CLOSE, WINDOW_ACTION_PICTURE]

# duration (in seconds) between two looks of the application at its own window
WINDOW_STATE_INTERVAL = 0.5

# reduced picture of a window: maximum size in pixels, quality from 0 to 100
WINDOW_PICTURE_WIDTH = 640
WINDOW_PICTURE_HEIGHT = 480
WINDOW_PICTURE_QUALITY = 75
