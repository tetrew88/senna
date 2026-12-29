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

# program of senna which starts the applications, next to the folder globalValues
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
