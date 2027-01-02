# Référence : valeurs partagées (`globalValues`)

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](README.md)

Ces valeurs sont utilisées par tout le core. Elles se changent dans le dossier [`globalValues`](../../globalValues), qui contient un fichier par thème, et jamais directement dans les classes.

## language and encoding values

Fichier : [`languageValues.py`](../../globalValues/languageValues.py)

```python
LANGUAGE = "fr"
BYTES_ENCODING = "utf-8"
```

## class values

Fichier : [`classValues.py`](../../globalValues/classValues.py)

```python
BASIC_SOURCE_NAME = "senna core"

# text given by str() when a class is not conform
NOT_CONFORM_TEXT = "class not conform"

# extension of the files read by the class registry for find the classes of the core
CLASS_FILE_EXTENSION = ".py"
```

## level values

Fichier : [`classValues.py`](../../globalValues/classValues.py)

```python
# used by classLevel, eventLevel and priority
LEVEL_DEFAULT = 0
LEVEL_LOW = 1
LEVEL_MEDIUM = 2
LEVEL_HIGH = 3
```

## error code values

Fichier : [`errorCodeValues.py`](../../globalValues/errorCodeValues.py)

```python
# same meaning as the codes of the web (http)
CODE_BAD_REQUEST = 400
CODE_ACCESS_DENIED = 403
CODE_NOT_FOUND = 404
CODE_TIMEOUT = 408
CODE_CONFLICT = 409
CODE_EXPIRED = 410
CODE_UNKNOWN_FORMAT = 415
CODE_NOT_CONFORM = 422
CODE_LOCKED = 423
CODE_FAILURE = 500
CODE_INSUFFICIENT_STORAGE = 507
```

## time values

Fichier : [`timeValues.py`](../../globalValues/timeValues.py)

```python
SECONDS_PER_MINUTE = 60
SECONDS_PER_HOUR = 3600
SECONDS_PER_DAY = 86400

# origin of the timestamps
UTC_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)

# texts of the datetimes made to be read by a user, and the iso text of the same datetime
# the text is in the local time of the computer: it changes from a computer to another, the iso text (in UTC) never changes
LOCAL_DATETIME_KEYS = {
    "strInstantiationDatetime": "instantiationDatetimeIsoFormat",
    "strLastModificationDatetime": "lastModificationDatetimeIsoFormat",
    "strEventDatetime": "eventDatetimeIsoFormat",
    "strMessageDatetime": "messageDatetimeIsoFormat"
}

# formats of the texts made to be read by a user, from the shortest to the longest
TEXT_FORMATS = ["short", "medium", "long", "full"]
```

## programmed task values

Fichier : [`programmedTaskValues.py`](../../globalValues/programmedTaskValues.py)

```python
# maximum number of characters of the name and of the action of a programmed task
MAX_PROGRAMMED_TASK_NAME_LENGTH = 100

# states of a programmed task
# waiting: it waits its next execution, running: its action is in progress, crashed: its last execution has failed (the next one is still planned)
# finished: it has no more execution
PROGRAMMED_TASK_WAITING = "waiting"
PROGRAMMED_TASK_RUNNING = "running"
PROGRAMMED_TASK_CRASHED = "crashed"
PROGRAMMED_TASK_FINISHED = "finished"
PROGRAMMED_TASK_STATES = [PROGRAMMED_TASK_WAITING, PROGRAMMED_TASK_RUNNING, PROGRAMMED_TASK_CRASHED, PROGRAMMED_TASK_FINISHED]

# maximum delay (in seconds) of an execution: after it (computer off, program stopped), the execution is missed
PROGRAMMED_TASK_MAXIMUM_DELAY = 60

# maximum duration (in seconds) between two executions of a task repeated regularly: 10 years, a bigger number is a mistake
MAX_PROGRAMMED_TASK_INTERVAL = 315360000
```

## programmed task manager values

Fichier : [`programmedTaskValues.py`](../../globalValues/programmedTaskValues.py)

```python
# duration (in seconds) between two looks of the manager at its tasks: a task starts at most this duration after its planned hour
PROGRAMMED_TASK_MANAGER_INTERVAL = 1.0

# maximum duration (in seconds) given to the actions in progress for end when the manager is stopped
PROGRAMMED_TASK_MANAGER_STOP_TIMEOUT = 5.0

# duration (in seconds) between two saves of the executions: the memory card of a Raspberry Pi wears out if it is written too often
PROGRAMMED_TASK_MANAGER_SAVE_INTERVAL = 60
```

## programmed task monitor values

Fichier : [`programmedTaskValues.py`](../../globalValues/programmedTaskValues.py)

```python
# problems of a programmed task
# blocked: its action never ends, late: its planned hour is exceeded and it is not launched, crashed: its last executions have all crashed
PROGRAMMED_TASK_BLOCKED_PROBLEM = "blocked"
PROGRAMMED_TASK_LATE_PROBLEM = "late"
PROGRAMMED_TASK_CRASHED_PROBLEM = "crashed"
PROGRAMMED_TASK_PROBLEMS = [PROGRAMMED_TASK_BLOCKED_PROBLEM, PROGRAMMED_TASK_LATE_PROBLEM, PROGRAMMED_TASK_CRASHED_PROBLEM]

# duration (in seconds) of an action from which it is blocked: 1 hour
PROGRAMMED_TASK_BLOCKED_DURATION = 3600

# number of crashes, one after the other, from which the monitor signals them: one crash alone is already signaled by the manager
PROGRAMMED_TASK_MAXIMUM_CRASHES = 3
```

## cron values

Fichier : [`programmedTaskValues.py`](../../globalValues/programmedTaskValues.py)

```python
# limits of the 5 fields of a cron text, in their order: "minute hour day month weekDay" ("0 22 * * *": every day at 22:00)
# week days: 0 is the sunday, 1 the monday... 7 is also the sunday
CRON_FIELDS = {
    "minutes": (0, 59),
    "hours": (0, 23),
    "days": (1, 31),
    "months": (1, 12),
    "weekDays": (0, 7)
}

# names accepted in the cron texts in place of the numbers
CRON_MONTH_NAMES = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}
CRON_WEEK_DAY_NAMES = {"sun": 0, "mon": 1, "tue": 2, "wed": 3, "thu": 4, "fri": 5, "sat": 6}

# short texts accepted in place of the 5 fields
CRON_SHORTCUTS = {
    "@hourly": "0 * * * *",
    "@daily": "0 0 * * *",
    "@midnight": "0 0 * * *",
    "@weekly": "0 0 * * 0",
    "@monthly": "0 0 1 * *",
    "@yearly": "0 0 1 1 *",
    "@annually": "0 0 1 1 *"
}

# number of days read for find the next execution of a cron text: the 29 february can be absent during 8 years (1896 -> 1904, 2096 -> 2104)
CRON_SEARCHED_DAYS = 3000

# a change of hour moves the clock of 1 hour (more in very rare cases): around it, the hours are not in their usual order (in hours)
CRON_HOUR_CHANGE_MARGIN = 3
```

## file and folder values

Fichier : [`fileValues.py`](../../globalValues/fileValues.py)

```python
# number of bytes read at each time: a very big file is never loaded in memory
FILE_CHUNK_SIZE = 8192

# keep only the permissions of a file or of a folder (read, write, execute)
PERMISSIONS_MASK = 0o777

# value of a junction in the st_reparse_tag given by Windows: a junction is a link between two folders
WINDOWS_JUNCTION_TAG = 0xA0000003

# invisible character added by some Windows editors at the beginning of a text file
TEXT_BOM = "\ufeff"
```

## json values

Fichier : [`fileValues.py`](../../globalValues/fileValues.py)

```python
# number of spaces at the beginning of the lines of a json file
JSON_INDENT = 4
```

## bytes file values

Fichier : [`fileValues.py`](../../globalValues/fileValues.py)

```python
# number of bytes read at the beginning of the file: a very big file is never loaded in memory
BYTES_SAMPLE_SIZE = 8192

# control characters never found in a text file (all except \a \b \t \n \v \f \r and escape)
BYTES_BINARY_CHARACTERS = frozenset(range(32)) - {7, 8, 9, 10, 11, 12, 13, 27} | {127}

# a text file in utf-16 or utf-32 contains null bytes: only these marks allow to recognize it
BYTES_TEXT_MARKS = (codecs.BOM_UTF8, codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE, codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)

# (format, ((position in the file, awaited bytes), ...))
BYTES_FORMAT_SIGNATURES = (
    ("png", ((0, b"\x89PNG\r\n\x1a\n"),)),
    ("jpeg", ((0, b"\xff\xd8\xff"),)),
    ("gif", ((0, b"GIF87a"),)),
    ("gif", ((0, b"GIF89a"),)),
    ("webp", ((0, b"RIFF"), (8, b"WEBP"))),
    ("tiff", ((0, b"II*\x00"),)),
    ("tiff", ((0, b"MM\x00*"),)),
    ("bmp", ((0, b"BM"),)),
    ("ico", ((0, b"\x00\x00\x01\x00"),)),
    ("pdf", ((0, b"%PDF-"),)),
    ("zip", ((0, b"PK\x03\x04"),)),
    ("zip", ((0, b"PK\x05\x06"),)),
    ("gzip", ((0, b"\x1f\x8b"),)),
    ("bzip2", ((0, b"BZh"), (4, b"1AY&SY"))),
    ("xz", ((0, b"\xfd7zXZ\x00"),)),
    ("7z", ((0, b"7z\xbc\xaf\x27\x1c"),)),
    ("rar", ((0, b"Rar!\x1a\x07"),)),
    ("tar", ((257, b"ustar"),)),
    ("wav", ((0, b"RIFF"), (8, b"WAVE"))),
    ("mp3", ((0, b"ID3"),)),
    ("ogg", ((0, b"OggS"),)),
    ("flac", ((0, b"fLaC"),)),
    ("mp4", ((4, b"ftyp"),)),
    ("sqlite", ((0, b"SQLite format 3\x00"),)),
    ("exe", ((0, b"MZ"),)),
    ("elf", ((0, b"\x7fELF"),))
)
```

## log values

Fichier : [`logValues.py`](../../globalValues/logValues.py)

```python
# levels of the entries of a log, from the least important to the most important
LOG_LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
BASIC_LOG_LEVEL = "INFO"
MINIMUM_LOG_LEVEL = "DEBUG"

# number of old log files kept by the rotation
MAX_LOG_ARCHIVES = 5

# size (in bytes) of the log of a monitor, of a network server or of a network client from which it becomes an archive: 5 MB
MAX_LOG_SIZE = 5242880
```

## system values

Fichier : [`systemValues.py`](../../globalValues/systemValues.py)

```python
# duration (in seconds) of the measure of the usage of the processor: the program waits during this time
PROCESSOR_MEASURE_DURATION = 0.1

# maximum duration (in seconds) of the command used for read the name of the processor of a mac
MACOS_COMMAND_TIMEOUT = 5

# units of the memory, each unit is 1024 times bigger than the previous one
MEMORY_FACTOR = 1024
MEMORY_UNITS = ["B", "KB", "MB", "GB", "TB", "PB"]

# address reserved for the documentations: it belongs to nobody and nothing is sent to it, it only allows to know the network used by the computer
NETWORK_TEST_ADDRESS = "192.0.2.1"
NETWORK_TEST_PORT = 80

# mac address given by the interfaces without mac address
EMPTY_MAC_ADDRESS = "00:00:00:00:00:00"

# names of the sensors of the processors: Intel, AMD, Raspberry Pi (recent and old systems)
PROCESSOR_SENSOR_NAMES = ["coretemp", "k10temp", "cpu_thermal", "cpu-thermal"]

# information files given by Linux: they do not exist on the other systems
PROCESSOR_FILE_PATH = "/proc/cpuinfo"
MODEL_FILE_PATH = "/proc/device-tree/model"

# devices which give keys to Linux, and numbers of the keys of the letters: the three rows of a keyboard
INPUT_DEVICES_FILE_PATH = "/proc/bus/input/devices"
LINUX_LETTERS_KEYS = [(16, 25), (30, 38), (44, 50)]

# questions asked to Windows: is it a computer (or a tablet without keyboard), and how many fingers the screen can feel
WINDOWS_TABLET_METRIC = 0x2003
WINDOWS_TOUCH_METRIC = 95
COMPATIBLE_FILE_PATH = "/proc/device-tree/compatible"
RASPBERRY_SYSTEM_FILE_PATH = "/etc/rpi-issue"

# answer to Windows: any program can put its window in front, until the next touch of the user
WINDOWS_ALL_PROGRAMS = -1
```

## process values

Fichier : [`processValues.py`](../../globalValues/processValues.py)

```python
# number of a process which is not known, or of a program which is not started
UNKNOWN_PROCESS_PID = -1

# maximum duration (in seconds) given to a program for end when it is asked to stop
PROCESS_STOP_TIMEOUT = 10

# maximum duration (in seconds) given to the computer for suspend or resume a program
PROCESS_SUSPENSION_TIMEOUT = 1

# duration (in seconds) between two checks when a program is awaited
PROCESS_CHECK_INTERVAL = 0.05

# maximum duration (in seconds) of the command used for ask to a program to stop on Windows
WINDOWS_COMMAND_TIMEOUT = 5

# number of ended programs kept in memory for know their exit code
MAX_ENDED_PROCESSES = 100

# status given by the computer to a suspended program, and to a program which is ended
SUSPENDED_PROCESS_STATUS = ["stopped", "suspended", "tracing-stop"]
ENDED_PROCESS_STATUS = ["zombie", "dead"]

# scripts executed by the terminal of Windows: their arguments could contain hidden commands
WINDOWS_SCRIPT_EXTENSIONS = (".bat", ".cmd")

# programs of the operating systems which must never be stopped or suspended (names in lower case)
PROTECTED_PROCESS_NAMES = {
    "Windows": ["system idle process", "system", "registry", "memory compression", "secure system", "smss.exe", "csrss.exe", "wininit.exe", "winlogon.exe", "services.exe", "lsass.exe", "lsaiso.exe", "svchost.exe"],
    "Linux": ["init", "systemd", "kthreadd", "systemd-journald", "systemd-logind", "systemd-udevd", "dbus-daemon", "dbus-broker"],
    "Darwin": ["kernel_task", "launchd", "windowserver", "loginwindow"]
}

# highest number of the processes used by the heart of the operating systems
PROTECTED_PROCESS_PIDS = {"Windows": 4, "Linux": 2, "Darwin": 1}

# number of the process which contains all the processes of the kernel of Linux
LINUX_KERNEL_PID = 2

# identifier of the last start of the computer, given by Linux: it does not exist on the other systems
BOOT_ID_FILE_PATH = "/proc/sys/kernel/random/boot_id"

# mark written in the environment of each program started by senna: it stays readable even if senna is started again
SENNA_PROCESS_MARK = "SENNA_PROCESS_MARK"

# name chosen by python, never change it: on Windows, it gives to the real python the path of the python of its virtual environment
PYTHON_LAUNCHER_VARIABLE = "__PYVENV_LAUNCHER__"

# maximum number of characters of the name of a program which uses senna, written in the mark
MAX_PROGRAM_NAME_LENGTH = 100

# files whose name says nothing about the program: the name of their folder is used
GENERIC_PROGRAM_FILE_NAMES = ["main", "__main__"]

# name of the program when it can not be deduced
BASIC_PROGRAM_NAME = "senna"
```

## application values

Fichier : [`applicationValues.py`](../../globalValues/applicationValues.py)

```python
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
```

## mod values

Fichier : [`modValues.py`](../../globalValues/modValues.py)

```python
# version of the core: a mod can ask a minimum version
SENNA_VERSION = "1.0.0"

# file which describes a mod, in its folder: name, version, author, description, startFile, sennaVersion, requiredMods
# (its texts, its size and its data folder follow the same rules as an application, see the application values)
MOD_SHEET_FILE_NAME = "mod.json"

# values used when they are not written in the sheet
BASIC_MOD_VERSION = "1.0.0"
BASIC_MOD_START_FILE = "main.py"
BASIC_MOD_SENNA_VERSION = "1.0.0"

# maximum number of mods required by a mod
MAX_REQUIRED_MODS = 100

# log written by senna in the data folder of a mod
MOD_LOG_FILE_NAME = "mod.log"

# file which keeps the mods authorized by the user, in the folder of senna of the user
MOD_AUTHORIZATIONS_FILE_NAME = "modAuthorizations.json"

# beginning of the python name given to the code of a mod: two mods can have files with the same name
MOD_MODULE_PREFIX = "sennaMod_"

# states of a mod
MOD_DISABLED = "disabled"
MOD_ENABLED = "enabled"
MOD_CRASHED = "crashed"
MOD_STATES = [MOD_DISABLED, MOD_ENABLED, MOD_CRASHED]
```

## graphic values

Fichier : [`graphicValues.py`](../../globalValues/graphicValues.py)

```python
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
```

## home page values

Fichier : [`homeValues.py`](../../globalValues/homeValues.py)

```python
# folders of the home page and of the applications of the user, in the folder .senna of the user
HOME_FOLDER_NAME = "home"
HOME_APPLICATIONS_FOLDER_NAME = "applications"

# file of the data folder which keeps the choices of the user, and their first values
HOME_CHOICES_FILE_NAME = "home.json"
HOME_CHOICES = {
    "page": "home",
    "sideBarIsVisible": True,
    "windowIsFullScreen": False,
    "taskBarSide": "left",
    "taskBarAlignment": "start",
    "lockDelay": 300,
    "widgets": []
}

# folder of the data folder which keeps the choices of each visitor who opens the home page in a browser, and name used without account
HOME_VISITORS_FOLDER_NAME = "visitors"
HOME_VISITOR_NAME = "house"

# log of the applications started by the home page, in its data folder
HOME_APPLICATIONS_LOG_FILE_NAME = "applications.log"

# picture that an application can put in its folder, shown in place of its first letter
HOME_ICON_FILE_NAME = "icon.png"

# pages of the home page: name, then icon (without icon, the page is not in the side bar)
HOME_PAGES = {
    "home": "\u2302",
    "applications": "\u25a6",
    "notifications": "\u2709",
    "mods": "\u2726",
    "settings": "\u2699",
    "application": "",
    "notification": "",
    "widgets": "",
    "login": "",
    "account": "",
    "users": "",
    "user": "",
    "userRights": "",
    "persons": "",
    "person": "",
    "personRelations": "",
    "personPreferences": "",
    "personAuthorizations": "",
    "rightsAges": ""
}

# pages shown only to a connected user, and only to an administrator
HOME_ACCOUNT_PAGES = ["account", "users", "user", "userRights", "persons", "person", "personRelations", "personPreferences", "personAuthorizations", "rightsAges"]

# maximum number of notifications shown: on the first page, and on their own page
HOME_UNREAD_NOTIFICATIONS_COUNT = 3
HOME_NOTIFICATIONS_COUNT = 20

# file of the data folder which keeps the session of the user who wants to stay connected, and duration in seconds between two checks of the session
HOME_SESSION_FILE_NAME = "session.key"
HOME_SESSION_INTERVAL = 5

# durations in seconds: between two looks at the applications, between two looks at the widgets, and life of a message
HOME_REFRESH_INTERVAL = 1
HOME_WIDGETS_INTERVAL = 0.1
HOME_MESSAGE_DURATION = 10

# duration in seconds between two searches of new applications
HOME_MONITOR_INTERVAL = 2

# biggest height of a row of cards, smallest and biggest height of a line in a card, in pixels
HOME_ROW_HEIGHT = 250
HOME_MINIMUM_LINE_HEIGHT = 30
HOME_LINE_HEIGHT = 48

# icons of the messages
HOME_MESSAGE_ICONS = {"information": "\u2709", "good": "\u2714", "warning": "\u26a0", "error": "\u26a0"}

# length of a line of a long text (short: a phone can show it), and maximum number of lines shown
HOME_LINE_LENGTH = 36
HOME_LINES_COUNT = 6
HOME_NOTIFICATION_LINES_COUNT = 20

# main colors proposed to the user: all are light, the dark text of a button stays readable
HOME_COLORS = ["#ff8a3d", "#5cc8ff", "#5fd38d", "#ffc857", "#ff7a90", "#c59bff"]

# texts shown to the user, a daughter of GraphicInterfaceApplication can change them with get_text
HOME_DAYS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
HOME_MONTHS = ["janvier", "f\u00e9vrier", "mars", "avril", "mai", "juin", "juillet", "ao\u00fbt", "septembre", "octobre", "novembre", "d\u00e9cembre"]
HOME_TEXTS = {
    "account": "Mon compte : {}",
    "accountField": "Son compte",
    "accountOfPerson": "Compte",
    "add": "Ajouter",
    "addWidget": "Ajouter un widget",
    "agesException": "Exception : Comptes, puis Droits",
    "agesHelp": "Trop jeune ou âge pas connu : droit refusé",
    "applications": "Mes applis",
    "askFolder": "Choisis le dossier de l'appli ou du mod",
    "author": "Auteur : {}",
    "authorize": "Autoriser",
    "back": "Retour",
    "barVisible": "Barre sur le c\u00f4t\u00e9",
    "birthDateField": "Né(e) le (JJ/MM/AAAA)",
    "categoryAdmin": "Administrateur",
    "categoryInvited": "Invit\u00e9",
    "categorySuperUser": "Habitant",
    "categoryUser": "Utilisateur",
    "changed": "Appli \u00e0 autoriser",
    "changedText": "\u00ab {} \u00bb : touche ici",
    "changePassword": "Changer le mot de passe",
    "chooseFirst": "Choisir un autre mot de passe",
    "color": "Couleur",
    "confirmRemoveUser": "Touche encore pour supprimer",
    "copied": "Ajout\u00e9 : {}",
    "copiedText": "V\u00e9rifie son auteur",
    "crashed": "Plant\u00e9e",
    "createUser": "Cr\u00e9er le compte",
    "display": "Affichage",
    "drop": "D\u00e9pose une appli ici",
    "dropMod": "D\u00e9pose un mod ici",
    "dropText": "Rien n'est lanc\u00e9 sans toi",
    "everyAge": "Tout âge",
    "existing": "D\u00e9j\u00e0 install\u00e9 : {}",
    "existingText": "Enl\u00e8ve l'ancien dossier",
    "failed": "Impossible d'ajouter : {}",
    "failedCopy": "La copie a \u00e9chou\u00e9",
    "failedFolder": "Ni appli, ni mod senna",
    "fieldRefused": "À corriger : {}",
    "firstUser": "Premier compte : administrateur",
    "forgetAccess": "Oublier cette appli",
    "fullScreen": "Plein \u00e9cran",
    "identity": "Identité",
    "inProgress": "En cours",
    "languageField": "Langue (fr, en...)",
    "login": "Connexion",
    "loginButton": "Se connecter",
    "loginFailed": "Connexion refus\u00e9e",
    "loginFailedText": "Nom ou mot de passe faux",
    "loginPaused": "Trop d'essais, attends {} s",
    "loginUnavailable": "Comptes indisponibles",
    "loginVisitor": "Session termin\u00e9e, recharge la page",
    "logout": "Se d\u00e9connecter",
    "modAuthorized": "Autoris\u00e9",
    "modRestart": "Red\u00e9marre l'accueil",
    "modRestartText": "apr\u00e8s un changement",
    "mods": "Mods de l'accueil",
    "newPassword": "Nouveau, {} caract\u00e8res ou plus",
    "newPerson": "Nouvelle personne",
    "newUser": "Nouveau compte",
    "no": "Non",
    "noAccess": "Aucune appli n'a demandé d'information",
    "noAccount": "Aucun",
    "noAuthor": "inconnu",
    "noInProgress": "Aucune appli en cours",
    "noNotification": "Aucune notification",
    "noPreference": "Sans avis",
    "noRelation": "Aucun lien",
    "notificationDate": "Re\u00e7ue : {}",
    "notificationErase": "Effacer",
    "notificationFrom": "De : {}",
    "notificationRepeated": "{} ({} fois)",
    "notifications": "Notifications",
    "notificationsErase": "Tout effacer",
    "notificationsMore": "Et {} de plus",
    "notificationsRead": "Tout marquer comme lu",
    "notificationTimes": "Re\u00e7ue {} fois",
    "noWidget": "{} n'a pas de widget",
    "oldPassword": "Mot de passe actuel",
    "otherPreferences": "Autres",
    "ownPreferences": "Mes préférences",
    "password": "Mot de passe",
    "passwordAgain": "Encore une fois",
    "passwordChanged": "Mot de passe chang\u00e9",
    "passwordChangedText": "Tes autres sessions sont ferm\u00e9es",
    "passwordDifferent": "Les deux textes sont diff\u00e9rents",
    "passwordFailed": "Mot de passe refus\u00e9",
    "passwordRefused": "V\u00e9rifie le mot de passe actuel",
    "passwordTooShort": "{} caract\u00e8res ou plus",
    "pin": "Code PIN",
    "pinAgain": "Encore une fois",
    "pinButton": "Choisir ce code",
    "pinChanged": "Code PIN enregistr\u00e9",
    "pinChangedText": "Il rouvre l'\u00e9cran verrouill\u00e9",
    "pinDifferent": "Les deux codes sont diff\u00e9rents",
    "pinFailed": "Code PIN refus\u00e9",
    "pinMissing": "Tu n'as pas de code PIN",
    "pinNew": "Nouveau code, {} \u00e0 {} chiffres",
    "pinRemove": "Enlever mon code",
    "pinRemoved": "Code PIN enlev\u00e9",
    "pinRemovedText": "Ton mot de passe rouvre l'\u00e9cran",
    "pinWrong": "{} \u00e0 {} chiffres, rien d'autre",
    "openApplication": "Ouvrir ici",
    "openFailed": "Impossible de l'ouvrir ici",
    "openFailedText": "Sans fen\u00eatre, ou plant\u00e9e",
    "personAuthorizations": "Accès des applis",
    "personAccount": "compte {}",
    "personChanged": "Personnes modifiées",
    "personFailed": "Pas enregistré",
    "personFailedText": "Valeur refusée ou déjà utilisée",
    "personOfUser": "Personne : {}",
    "persons": "Personnes",
    "pictureField": "Photo (fichier)",
    "preferences": "Préférences",
    "preferencesOf": "Préférences : {}",
    "quit": "Quitter l'accueil",
    "relations": "Famille et amis",
    "relationsOf": "Famille et amis : {}",
    "removePerson": "Supprimer la personne",
    "removeUser": "Supprimer le compte",
    "resetPassword": "Donner un mot de passe",
    "resetRights": "Droits de sa cat\u00e9gorie",
    "revoke": "Retirer l'autorisation",
    "rightChanged": "{} (chang\u00e9)",
    "rightsAges": "Âges pour les droits",
    "running": "En cours",
    "save": "Enregistrer",
    "start": "Lancer",
    "startOnComputer": "Lancer sur la machine",
    "state": "\u00c9tat : {}",
    "stayConnected": "Rester connect\u00e9",
    "stop": "Arr\u00eater",
    "stopped": "Arr\u00eat\u00e9e",
    "systemFailedText": "Choisis un mot de passe pour senna",
    "systemPassword": "Mot de passe de cet ordinateur",
    "systemRefused": "Ce n'est pas le mot de passe de cet ordinateur",
    "systemUser": "Compte de base : {}",
    "themeFailed": "Couleur pas enregistr\u00e9e",
    "themeFailedText": "V\u00e9rifie graphicTheme.json",
    "title": "senna",
    "touchToStart": "Lancer {}",
    "unauthorized": "Pas autoris\u00e9e",
    "unauthorizedText": "Connais-tu son auteur ?",
    "unknownAge": "Pas connu",
    "userChanged": "Compte modifi\u00e9",
    "userChangedText": "C'est enregistr\u00e9",
    "userCreated": "Compte cr\u00e9\u00e9",
    "userCreatedText": "Touche son nom pour ses droits",
    "userFailed": "Compte refus\u00e9",
    "userFailedText": "Nom vide ou d\u00e9j\u00e0 utilis\u00e9",
    "userIsActive": "Peut se connecter",
    "userLine": "{} ({})",
    "userName": "Nom",
    "userRefused": "Impossible, dernier admin ?",
    "userRights": "Droits",
    "userRightsOf": "Droits : {}",
    "users": "Comptes",
    "version": "Version : {}",
    "waiting": "Red\u00e9marre",
    "widget": "Widget sur l'accueil",
    "widgets": "Widgets de l'accueil",
    "years": "{} ans",
    "yes": "Oui"
}
```

## interface values

Fichier : [`interfaceValues.py`](../../globalValues/interfaceValues.py)

```python
# states of an interface: spared, the interface of senna has taken its place after too many crashes
INTERFACE_CLOSED = "closed"
INTERFACE_OPEN = "open"
INTERFACE_CRASHED = "crashed"
INTERFACE_SPARED = "spared"
INTERFACE_STATES = [INTERFACE_CLOSED, INTERFACE_OPEN, INTERFACE_CRASHED, INTERFACE_SPARED]

# names of the programs watched by an InterfaceMonitor: the interface of the system, and the spare one
INTERFACE_PROCESS_NAME = "interface"
SPARE_INTERFACE_PROCESS_NAME = "spareInterface"

# duration in seconds between two looks at the interface, and maximum duration given to it for close itself
INTERFACE_MONITOR_INTERVAL = 2
INTERFACE_STOP_TIMEOUT = 10

# log of the monitor of the interface, and first choices given to its window: in the data folder of the interface
INTERFACE_LOG_FILE_NAME = "interface.log"
INTERFACE_CHOICES_FILE_NAME = "interface.json"

# reasons of a failure, written in the subEvent of the errors
INTERFACE_ALREADY_ENABLED = "already enabled"
INTERFACE_NO_LAUNCHER = "no program to start"
INTERFACE_NOT_ENABLED = "not enabled"
INTERFACE_NOT_STARTED = "program not started"
INTERFACE_STILL_RUNNING = "program still in progress"

# graphic interface: its name, and the file which opens the one of senna
GRAPHIC_INTERFACE_NAME = "graphicInterface"
GRAPHIC_INTERFACE_LAUNCHER_FILE_NAME = "graphicInterfaceLauncher.py"

# web interface: its name, and the file which opens the server of senna
WEB_INTERFACE_NAME = "webInterface"
WEB_INTERFACE_LAUNCHER_FILE_NAME = "webInterfaceLauncher.py"

# durations in seconds without touch before the lock of the session, proposed to the user (0: never), and the first one
GRAPHIC_INTERFACE_LOCK_DELAYS = [0, 60, 300, 900, 1800]
GRAPHIC_INTERFACE_LOCK_DELAY = 300
```

## home automation values

Fichier : [`homeAutomationValues.py`](../../globalValues/homeAutomationValues.py)

```python
# maximum number of characters of the name of a device, of its role, of its protocol, of its program, of its manufacturer, of its model and of its values
MAX_HOME_AUTOMATION_NAME_LENGTH = 100

# maximum number of characters of the address of a device
MAX_HOME_AUTOMATION_ADDRESS_LENGTH = 200

# maximum number of characters of the key of a value of a device
MAX_HOME_AUTOMATION_VALUE_KEY_LENGTH = 200

# maximum number of characters of a value of a device, when it is a text
MAX_HOME_AUTOMATION_VALUE_TEXT_LENGTH = 1000

# roles proposed for a device: what it does in the domicile (any other text is accepted, a mod can use its own roles)
HOME_AUTOMATION_ROLE_LIGHTING = "lighting"
HOME_AUTOMATION_ROLE_DOOR_OPENING = "doorOpening"
HOME_AUTOMATION_ROLE_GATE_OPENING = "gateOpening"
HOME_AUTOMATION_ROLE_SHUTTER = "shutter"
HOME_AUTOMATION_ROLE_HEATING = "heating"
HOME_AUTOMATION_ROLE_VENTILATION = "ventilation"
HOME_AUTOMATION_ROLE_WATERING = "watering"
HOME_AUTOMATION_ROLE_SOCKET = "socket"
HOME_AUTOMATION_ROLE_ALARM = "alarm"
HOME_AUTOMATION_ROLE_MEASURE = "measure"
HOME_AUTOMATION_ROLE_LOCKING = "locking"
HOME_AUTOMATION_ROLES = [HOME_AUTOMATION_ROLE_LIGHTING, HOME_AUTOMATION_ROLE_DOOR_OPENING, HOME_AUTOMATION_ROLE_GATE_OPENING, HOME_AUTOMATION_ROLE_SHUTTER, HOME_AUTOMATION_ROLE_HEATING, HOME_AUTOMATION_ROLE_VENTILATION, HOME_AUTOMATION_ROLE_WATERING, HOME_AUTOMATION_ROLE_SOCKET, HOME_AUTOMATION_ROLE_ALARM, HOME_AUTOMATION_ROLE_MEASURE, HOME_AUTOMATION_ROLE_LOCKING]

# duration (in seconds) given to a device for confirm a content asked, and for give its first answer after the start of the monitor
HOME_AUTOMATION_ANSWER_LIMIT = 60.0

# duration (in seconds) without any sign of a device before the alert: a sensor with a battery can sleep for hours
HOME_AUTOMATION_SILENCE_LIMIT = 86400.0

# states of a device watched by a home automation device monitor
HOME_AUTOMATION_DEVICE_UNKNOWN = "unknown"
HOME_AUTOMATION_DEVICE_REACHABLE = "reachable"
HOME_AUTOMATION_DEVICE_UNREACHABLE = "unreachable"

# keys of the values that the classes of devices of the core give to their devices
HOME_AUTOMATION_VALUE_ON = "on"
HOME_AUTOMATION_VALUE_BRIGHTNESS = "brightness"
HOME_AUTOMATION_VALUE_COLOR = "color"
HOME_AUTOMATION_VALUE_DETECTED = "detected"
HOME_AUTOMATION_VALUE_MEASURE = "measure"
HOME_AUTOMATION_VALUE_POSITION = "position"
HOME_AUTOMATION_VALUE_MOVEMENT = "movement"
HOME_AUTOMATION_VALUE_DOOR_LOCKED = "doorLocked"
HOME_AUTOMATION_VALUE_JAMMED = "jammed"
HOME_AUTOMATION_VALUE_WANTED_TEMPERATURE = "wantedTemperature"
HOME_AUTOMATION_VALUE_THERMOSTAT_MODE = "thermostatMode"
HOME_AUTOMATION_VALUE_HEATING = "heating"
HOME_AUTOMATION_VALUE_VALVE_OPEN = "valveOpen"
HOME_AUTOMATION_VALUE_VOLUME = "volume"

# keys which are also types of measure: a plug and a thermostat measure their place like a sensor, see PlaceTool
HOME_AUTOMATION_VALUE_POWER = "power"
HOME_AUTOMATION_VALUE_ENERGY = "energy"
HOME_AUTOMATION_VALUE_TEMPERATURE = "temperature"

# limits of the brightness of a light, in %: the protocol converts them (0 to 99 for Z-Wave, 0 to 254 for Zigbee...)
MIN_LIGHT_BRIGHTNESS = 0
MAX_LIGHT_BRIGHTNESS = 100

# limits of the position of a cover, in %: 0 is closed, 100 is open
MIN_COVER_POSITION = 0
MAX_COVER_POSITION = 100

# movements of a cover, and their names shown to the user
COVER_OPENING = "opening"
COVER_CLOSING = "closing"
COVER_STOPPED = "stopped"
COVER_MOVEMENTS_CHOICES = [
    {"value": COVER_OPENING, "name": "opening"},
    {"value": COVER_STOPPED, "name": "stopped"},
    {"value": COVER_CLOSING, "name": "closing"}
]
COVER_MOVEMENTS = [choice["value"] for choice in COVER_MOVEMENTS_CHOICES]

# types proposed for a cover (any other text is accepted)
COVER_SHUTTER = "shutter"
COVER_BLIND = "blind"
COVER_CURTAIN = "curtain"
COVER_AWNING = "awning"
COVER_GARAGE_DOOR = "garageDoor"
COVER_GATE = "gate"
COVER_TYPES = [COVER_SHUTTER, COVER_BLIND, COVER_CURTAIN, COVER_AWNING, COVER_GARAGE_DOOR, COVER_GATE]

# covers which are not shutters: an order given to all the shutters must not open the domicile
COVER_ROLES = {COVER_GARAGE_DOOR: HOME_AUTOMATION_ROLE_GATE_OPENING, COVER_GATE: HOME_AUTOMATION_ROLE_GATE_OPENING}

# usual limits of the wanted temperature of a thermostat, in °C (float: the thermostat accepts 19.5)
MIN_WANTED_TEMPERATURE = 5.0
MAX_WANTED_TEMPERATURE = 30.0

# modes of a thermostat, and their names shown to the user
THERMOSTAT_OFF = "off"
THERMOSTAT_HEAT = "heat"
THERMOSTAT_COOL = "cool"
THERMOSTAT_AUTO = "auto"
THERMOSTAT_MODES_CHOICES = [
    {"value": THERMOSTAT_OFF, "name": "off"},
    {"value": THERMOSTAT_HEAT, "name": "heat"},
    {"value": THERMOSTAT_COOL, "name": "cool"},
    {"value": THERMOSTAT_AUTO, "name": "auto"}
]
THERMOSTAT_MODES = [choice["value"] for choice in THERMOSTAT_MODES_CHOICES]

# types proposed for a valve: what goes through it (any other text is accepted)
VALVE_WATER = "water"
VALVE_GAS = "gas"
VALVE_WATERING = "watering"
VALVE_HEATING = "heating"
VALVE_TYPES = [VALVE_WATER, VALVE_GAS, VALVE_WATERING, VALVE_HEATING]

# limits of the volume of a siren, in %
MIN_SIREN_VOLUME = 0
MAX_SIREN_VOLUME = 100

# types proposed for a sensor which only answers yes or no: what it detects (any other text is accepted)
BINARY_SENSOR_MOTION = "motion"
BINARY_SENSOR_PRESENCE = "presence"
BINARY_SENSOR_DOOR = "door"
BINARY_SENSOR_WINDOW = "window"
BINARY_SENSOR_LEAK = "leak"
BINARY_SENSOR_SMOKE = "smoke"
BINARY_SENSOR_GAS = "gas"
BINARY_SENSOR_VIBRATION = "vibration"
BINARY_SENSOR_TYPES = [BINARY_SENSOR_MOTION, BINARY_SENSOR_PRESENCE, BINARY_SENSOR_DOOR, BINARY_SENSOR_WINDOW, BINARY_SENSOR_LEAK, BINARY_SENSOR_SMOKE, BINARY_SENSOR_GAS, BINARY_SENSOR_VIBRATION]

# types proposed for a sensor which gives a number: what it measures (any other text is accepted)
MEASURE_SENSOR_TEMPERATURE = "temperature"
MEASURE_SENSOR_HUMIDITY = "humidity"
MEASURE_SENSOR_LUMINOSITY = "luminosity"
MEASURE_SENSOR_PRESSURE = "pressure"
MEASURE_SENSOR_POWER = "power"
MEASURE_SENSOR_ENERGY = "energy"
MEASURE_SENSOR_AIR_QUALITY = "airQuality"

# usual unit of each type of measure
MEASURE_SENSOR_UNITS = {MEASURE_SENSOR_TEMPERATURE: "°C", MEASURE_SENSOR_HUMIDITY: "%", MEASURE_SENSOR_LUMINOSITY: "lx", MEASURE_SENSOR_PRESSURE: "hPa", MEASURE_SENSOR_POWER: "W", MEASURE_SENSOR_ENERGY: "kWh", MEASURE_SENSOR_AIR_QUALITY: "ppm"}
MEASURE_SENSOR_TYPES = list(MEASURE_SENSOR_UNITS)

# measures which are added when a place has several sensors: two sockets of 100 W use 200 W. The others give their average
MEASURE_SENSOR_SUMMED_TYPES = [MEASURE_SENSOR_POWER, MEASURE_SENSOR_ENERGY]

# change of a measure of a place which deserves an event: a smaller one is only the hesitation of the sensors (0: each change)
MEASURE_SENSOR_STEPS = {MEASURE_SENSOR_TEMPERATURE: 0.1, MEASURE_SENSOR_HUMIDITY: 1, MEASURE_SENSOR_LUMINOSITY: 10, MEASURE_SENSOR_PRESSURE: 1, MEASURE_SENSOR_POWER: 5, MEASURE_SENSOR_ENERGY: 0.1, MEASURE_SENSOR_AIR_QUALITY: 25}

# units converted before the calculation of the measure of a place: number * factor + offset gives the number in the other unit
MEASURE_UNIT_CONVERSIONS = {
    "°F": {"unit": "°C", "factor": 5 / 9, "offset": -160 / 9},
    "kW": {"unit": "W", "factor": 1000, "offset": 0},
    "Wh": {"unit": "kWh", "factor": 0.001, "offset": 0}
}

# number of decimals kept in the measure of a place
PLACE_MEASURE_DECIMALS = 2

# buttons of a remote control: key of their values (button1, button2...) and maximum number of buttons
HOME_AUTOMATION_VALUE_BUTTON = "button"
MAX_REMOTE_CONTROLLER_BUTTONS = 100

# gestures on a button: a real remote control does not know all of them
BUTTON_SHORT_PRESS = "shortPress"
BUTTON_DOUBLE_PRESS = "doublePress"
BUTTON_TRIPLE_PRESS = "triplePress"
BUTTON_LONG_PRESS = "longPress"
BUTTON_RELEASE = "release"
BUTTON_SWIPE_UP = "swipeUp"
BUTTON_SWIPE_DOWN = "swipeDown"

# gestures and their names shown to the user, the release comes after a long press
BUTTON_GESTURES_CHOICES = [
    {"value": BUTTON_SHORT_PRESS, "name": "short press"},
    {"value": BUTTON_DOUBLE_PRESS, "name": "double press"},
    {"value": BUTTON_TRIPLE_PRESS, "name": "triple press"},
    {"value": BUTTON_LONG_PRESS, "name": "long press"},
    {"value": BUTTON_RELEASE, "name": "release"},
    {"value": BUTTON_SWIPE_UP, "name": "swipe up"},
    {"value": BUTTON_SWIPE_DOWN, "name": "swipe down"}
]
BUTTON_GESTURES = [choice["value"] for choice in BUTTON_GESTURES_CHOICES]

# names of the protocols written in the core (a mod can add its own ones: any other text is accepted)
HOME_AUTOMATION_PROTOCOL_ZWAVE = "zwave"

# Z-Wave: numbers of the devices of a network (the ones between the two ranges are reserved, the second range is Z-Wave Long Range)
MAX_ZWAVE_NODE_ID = 232
MIN_ZWAVE_LONG_RANGE_NODE_ID = 256
MAX_ZWAVE_LONG_RANGE_NODE_ID = 4000

# Z-Wave: maximum number of endpoints of a device, and maximum value of the numbers of its manufacturer and of its model
MAX_ZWAVE_ENDPOINTS = 127
MAX_ZWAVE_IDENTIFIER = 65535

# Z-Wave: security of the messages of a device, "" if it is unknown. Never the keys: they stay in the program which controls the network
ZWAVE_SECURITY_NONE = "none"
ZWAVE_SECURITY_S0 = "s0"
ZWAVE_SECURITY_S2_UNAUTHENTICATED = "s2Unauthenticated"
ZWAVE_SECURITY_S2_AUTHENTICATED = "s2Authenticated"
ZWAVE_SECURITY_S2_ACCESS_CONTROL = "s2AccessControl"
ZWAVE_SECURITY_CLASSES = [ZWAVE_SECURITY_NONE, ZWAVE_SECURITY_S0, ZWAVE_SECURITY_S2_UNAUTHENTICATED, ZWAVE_SECURITY_S2_AUTHENTICATED, ZWAVE_SECURITY_S2_ACCESS_CONTROL]

# name of the HomeAutomationDeviceManager given to the scenarios, see add_program_manager of ScenarioManager
HOME_AUTOMATION_DEVICE_MANAGER = "homeAutomationDeviceManager"

# status of a protocol: only a started protocol speaks to its devices
PROTOCOL_STOPPED = "stopped"
PROTOCOL_STARTING = "starting"
PROTOCOL_STARTED = "started"
PROTOCOL_STOPPING = "stopping"
PROTOCOL_CONNECTION_LOST = "connectionLost"

# durations (in seconds) between two tries for start again a protocol: the first one, doubled after each failure, and the longest one
PROTOCOL_RETRY_INTERVAL = 10.0
PROTOCOL_MAX_RETRY_INTERVAL = 300.0

# number of failed tries before the alert: a USB key plugged again quickly is not signaled
PROTOCOL_ALERT_ATTEMPTS = 3

# search of new devices, durations in seconds: the normal one and the longest one (during a search, a network can accept any device)
PROTOCOL_SEARCH_DURATION = 60.0
PROTOCOL_MAX_SEARCH_DURATION = 600.0

# maximum number of new devices which wait for the choice of the user, for each protocol
PROTOCOL_MAX_NEW_DEVICES = 100
```

## values of the elements which change a device: HomeAutomationDeviceEditor and HomeAutomationDeviceValueEditor

Fichier : [`deviceEditorValues.py`](../../globalValues/deviceEditorValues.py)

```python
# sizes in pixels: a row of the editor, smallest width of a column, a switch, a button, a palette of colors, a field
DEVICE_EDITOR_ROW_HEIGHT = 40
DEVICE_EDITOR_COLUMN_WIDTH = 300
DEVICE_EDITOR_SWITCH_WIDTH = 60
DEVICE_EDITOR_BUTTON_WIDTH = 40
DEVICE_EDITOR_SEND_WIDTH = 110
DEVICE_EDITOR_PALETTE_HEIGHT = 220
DEVICE_EDITOR_FIELD_HEIGHT = 44

# maximum number of values shown together: a Z-Wave device can have 100 settings, the next ones are on the next page
DEVICE_EDITOR_MAX_VALUES = 20

# maximum number of steps of a slider: with more, the finger can not choose the number, the user writes it
DEVICE_EDITOR_MAX_STEPS = 1000

# texts shown to the user, a daughter of HomeAutomationDeviceEditor can change them with get_text
DEVICE_EDITOR_TEXTS = {
    "allValues": "Tous les r\u00e9glages",
    "disabled": "D\u00e9sactiv\u00e9 : il ne re\u00e7oit aucun ordre",
    "hidden": "cach\u00e9",
    "next": "Suite",
    "noDevice": "Aucun appareil choisi",
    "noValue": "Rien \u00e0 r\u00e9gler",
    "off": "non",
    "on": "oui",
    "page": "Page {} / {}",
    "previous": "Retour",
    "refused": "refus\u00e9",
    "send": "Changer",
    "unknown": "inconnu",
    "unreachable": "Ne r\u00e9pond pas : il ne re\u00e7oit aucun ordre",
    "waiting": "{} (demand\u00e9)"
}

# words written by the core (keys of the values, attributes, roles, types, gestures) and their text for the user: the other ones are shown as they are
DEVICE_EDITOR_WORDS = {
    "on": "Allum\u00e9",
    "brightness": "Luminosit\u00e9",
    "color": "Couleur",
    "detected": "D\u00e9tection",
    "measure": "Mesure",
    "position": "Position",
    "movement": "Mouvement",
    "doorLocked": "Verrouill\u00e9e",
    "jammed": "Bloqu\u00e9e",
    "wantedTemperature": "Temp\u00e9rature voulue",
    "thermostatMode": "Mode",
    "valveOpen": "Ouverte",
    "volume": "Volume",
    "homeAutomationDeviceName": "Nom",
    "homeAutomationDevicePlaceId": "Pi\u00e8ce",
    "homeAutomationDeviceRole": "R\u00f4le",
    "homeAutomationDeviceManufacturer": "Fabricant",
    "homeAutomationDeviceModel": "Mod\u00e8le",
    "isActive": "Activ\u00e9",
    "lightBulbSocket": "Culot de l'ampoule",
    "ledStripLength": "Longueur du ruban",
    "ledStripLedCount": "Nombre de LED",
    "relayPulseDuration": "Dur\u00e9e avant l'arr\u00eat",
    "binarySensorType": "Ce qu'il d\u00e9tecte",
    "measureSensorType": "Ce qu'il mesure",
    "coverType": "Type de fermeture",
    "valveType": "Ce qui passe dedans",
    "sirenMaximumDuration": "Dur\u00e9e maximum",
    "unknown": "Inconnu",
    "lighting": "\u00c9clairage",
    "doorOpening": "Porte",
    "gateOpening": "Portail",
    "shutter": "Volet",
    "heating": "Chauffage",
    "ventilation": "Ventilation",
    "watering": "Arrosage",
    "socket": "Prise",
    "alarm": "Alarme",
    "locking": "Serrure",
    "opening": "Ouverture",
    "closing": "Fermeture",
    "stopped": "Arr\u00eat",
    "blind": "Store",
    "curtain": "Rideau",
    "awning": "Store banne",
    "garageDoor": "Porte de garage",
    "gate": "Portail",
    "off": "\u00c9teint",
    "heat": "Chauffer",
    "cool": "Refroidir",
    "auto": "Automatique",
    "water": "Eau",
    "motion": "Mouvement",
    "presence": "Pr\u00e9sence",
    "door": "Porte",
    "window": "Fen\u00eatre",
    "leak": "Fuite d'eau",
    "smoke": "Fum\u00e9e",
    "gas": "Gaz",
    "vibration": "Vibration",
    "temperature": "Temp\u00e9rature",
    "humidity": "Humidit\u00e9",
    "luminosity": "Lumi\u00e8re",
    "pressure": "Pression",
    "power": "Puissance",
    "energy": "\u00c9nergie",
    "airQuality": "Qualit\u00e9 de l'air",
    "short press": "Appui court",
    "double press": "Double appui",
    "triple press": "Triple appui",
    "long press": "Appui long",
    "release": "Rel\u00e2ch\u00e9",
    "swipe up": "Glissement vers le haut",
    "swipe down": "Glissement vers le bas"
}
```

## scenario values

Fichier : [`scenarioValues.py`](../../globalValues/scenarioValues.py)

```python
# maximum number of characters of the name of a scenario, of the name of an action and of the reason of a failure
MAX_SCENARIO_NAME_LENGTH = 100

# states of a scenario
# waiting: it was never launched, running: its actions are in progress, succeeded: its last execution did everything
# failed: at least one action of its last execution has failed (the other ones were done), stopped: its last execution was stopped before the end
SCENARIO_WAITING = "waiting"
SCENARIO_RUNNING = "running"
SCENARIO_SUCCEEDED = "succeeded"
SCENARIO_FAILED = "failed"
SCENARIO_STOPPED = "stopped"
SCENARIO_STATES = [SCENARIO_WAITING, SCENARIO_RUNNING, SCENARIO_SUCCEEDED, SCENARIO_FAILED, SCENARIO_STOPPED]

# targets of an order: one device, all the devices of a place, or all the devices of the domicile
SCENARIO_TARGET_DEVICE = "device"
SCENARIO_TARGET_PLACE = "place"
SCENARIO_TARGET_DOMICILE = "domicile"
SCENARIO_TARGETS = [SCENARIO_TARGET_DEVICE, SCENARIO_TARGET_PLACE, SCENARIO_TARGET_DOMICILE]

# maximum duration (in seconds) of a wait between two actions: 1 day, a longer one is the work of a programmed task
MAX_SCENARIO_WAIT_DURATION = 86400

# reasons of the failure of an action (a mod can give its own ones: any other short text is accepted)
SCENARIO_FAILURE_ACTION_UNKNOWN = "actionUnknown"
SCENARIO_FAILURE_ANSWER_NOT_CONFORM = "answerNotConform"
SCENARIO_FAILURE_NO_DEVICE_MANAGER = "noDeviceManager"
SCENARIO_FAILURE_DEVICE_NOT_FOUND = "deviceNotFound"
SCENARIO_FAILURE_DEVICE_NOT_REACHABLE = "deviceNotReachable"
SCENARIO_FAILURE_ORDER_REFUSED = "orderRefused"
SCENARIO_FAILURE_SCENARIO_NOT_FOUND = "scenarioNotFound"
SCENARIO_FAILURE_SCENARIO_NOT_LAUNCHED = "scenarioNotLaunched"
SCENARIO_FAILURE_SCENARIO_FAILED = "scenarioFailed"

# problems of a scenario, signaled by its monitor
# blocked: its execution never ends, failed: its last executions have all failed
SCENARIO_BLOCKED_PROBLEM = "blocked"
SCENARIO_FAILED_PROBLEM = "failed"
SCENARIO_PROBLEMS = [SCENARIO_BLOCKED_PROBLEM, SCENARIO_FAILED_PROBLEM]

# duration (in seconds) of an execution from which it is blocked, the waits of the scenario are added to it: 5 minutes
SCENARIO_BLOCKED_DURATION = 300

# number of failures, one after the other, from which the monitor signals them: one failure alone is already signaled by the manager
SCENARIO_MAXIMUM_FAILURES = 3

# comparisons of the content of a device, used by the triggers and by the conditions
# any: all the new contents are accepted (only for a trigger), lower and higher: only for the numbers
SCENARIO_COMPARISON_ANY = "any"
SCENARIO_COMPARISON_EQUAL = "equal"
SCENARIO_COMPARISON_DIFFERENT = "different"
SCENARIO_COMPARISON_LOWER = "lower"
SCENARIO_COMPARISON_HIGHER = "higher"
SCENARIO_COMPARISONS = [SCENARIO_COMPARISON_ANY, SCENARIO_COMPARISON_EQUAL, SCENARIO_COMPARISON_DIFFERENT, SCENARIO_COMPARISON_LOWER, SCENARIO_COMPARISON_HIGHER]
SCENARIO_CONDITION_COMPARISONS = [SCENARIO_COMPARISON_EQUAL, SCENARIO_COMPARISON_DIFFERENT, SCENARIO_COMPARISON_LOWER, SCENARIO_COMPARISON_HIGHER]

# days of the week, used by the conditions: 0 is monday, 6 is sunday
SCENARIO_WEEK_DAYS = [0, 1, 2, 3, 4, 5, 6]
```

## notification values

Fichier : [`notificationValues.py`](../../globalValues/notificationValues.py)

```python
# maximum number of characters of the title, of the name of the sender, and of the text of a notification
MAX_NOTIFICATION_TITLE_LENGTH = 100
MAX_NOTIFICATION_TEXT_LENGTH = 500

# levels of a notification, from the quietest to the most important (good: good news, warning: to look at, error: a problem)
NOTIFICATION_LEVEL_INFORMATION = "information"
NOTIFICATION_LEVEL_GOOD = "good"
NOTIFICATION_LEVEL_WARNING = "warning"
NOTIFICATION_LEVEL_ERROR = "error"
NOTIFICATION_LEVELS = [NOTIFICATION_LEVEL_INFORMATION, NOTIFICATION_LEVEL_GOOD, NOTIFICATION_LEVEL_WARNING, NOTIFICATION_LEVEL_ERROR]

# maximum number of notifications kept: a new one takes the place of the oldest one
MAX_NOTIFICATIONS = 100

# name of the NotificationManager given to the scenarios, see add_program_manager of ScenarioManager
NOTIFICATION_MANAGER = "notificationManager"

# folder of the notifications in the folder .senna of the user: all the programs of this user share it
NOTIFICATIONS_FOLDER_NAME = "notifications"
NOTIFICATIONS_FILE_NAME = "notifications.sen"
NOTIFICATIONS_LOG_FILE_NAME = "notifications.log"

# reasons of the failure of the action which sends a notification, see ScenarioAction
SCENARIO_FAILURE_NO_NOTIFICATION_MANAGER = "noNotificationManager"
SCENARIO_FAILURE_NOTIFICATION_NOT_SENT = "notificationNotSent"
```

## shared elements values

Fichier : [`sharedElementValues.py`](../../globalValues/sharedElementValues.py)

```python
# reasons of the refusal of an element, written in the subEvent of the errors: see SharedElementManager
SHARED_ELEMENT_NOT_CONFORM = "element not conform"
SHARED_ELEMENT_NOT_CHANGED = "element not changed"
SHARED_ELEMENT_NOT_SAVED = "element not saved"
SHARED_ELEMENT_TOO_MANY = "too many elements"
SHARED_ELEMENT_STORAGE_NOT_READY = "storage not ready"
```

## note values

Fichier : [`noteValues.py`](../../globalValues/noteValues.py)

```python
# maximum number of characters of a note, and of the name of its category or of its author
MAX_NOTE_TEXT_LENGTH = 300
MAX_NOTE_NAME_LENGTH = 50

# categories used by senna (a system or a mod can use its own names)
NOTE_CATEGORY_MEMO = "memo"
NOTE_CATEGORY_SHOPPING = "shopping"
NOTE_CATEGORY_CALENDAR = "calendar"

# states of a note
NOTE_STATE_TO_DO = "toDo"
NOTE_STATE_DONE = "done"
NOTE_STATES = [NOTE_STATE_TO_DO, NOTE_STATE_DONE]

# maximum number of notes kept, all categories together: a new one is refused, nothing is erased alone
MAX_NOTES = 500

# folder of the notes in the folder .senna of the user: all the programs of this user share it
NOTES_FOLDER_NAME = "notes"
NOTES_FILE_NAME = "notes.sen"
NOTES_LOG_FILE_NAME = "notes.log"
```

## backup values

Fichier : [`backupValues.py`](../../globalValues/backupValues.py)

```python
# maximum number of characters of the name of a backup, of its category or of its owner
MAX_BACKUP_NAME_LENGTH = 50

# longest content of a backup, in characters once written in json
MAX_BACKUP_CONTENT_LENGTH = 1000000

# categories used by senna (a system or a mod can use its own names)
BACKUP_CATEGORY_HOME = "home"

# maximum number of backups kept: after it a new one is refused, nothing chosen by the user is erased alone
MAX_BACKUPS = 200

# number of automatic backups kept for each owner in each category: the oldest ones leave their place
MAX_AUTOMATIC_BACKUPS = 5

# folder of the backups in the folder .senna of the user: all the programs of this user share it
BACKUPS_FOLDER_NAME = "backups"
BACKUPS_FILE_NAME = "backups.sen"
BACKUPS_LOG_FILE_NAME = "backups.log"

# end of the name of an exported file, and number written in it: an older senna refuses a newer file
BACKUP_FILE_EXTENSION = ".senna-backup.json"
BACKUP_FILE_VERSION = 1

# reasons of a refusal, written in the subEvent of the errors
BACKUP_CONTENT_REFUSED = "content refused by the program"
BACKUP_FILE_NOT_READ = "file not readable"
BACKUP_FILE_NOT_WRITTEN = "file not written"
BACKUP_FILE_OTHER_CATEGORY = "file of another category"
```

## child mode values

Fichier : [`childModeValues.py`](../../globalValues/childModeValues.py)

```python
# states of the child mode of an account
CHILD_MODE_STATE_ENABLED = "enabled"
CHILD_MODE_STATE_DISABLED = "disabled"
CHILD_MODE_STATES = [CHILD_MODE_STATE_ENABLED, CHILD_MODE_STATE_DISABLED]

# reasons for which the screen is refused to a child, also names of texts of GRAPHIC_LOCK_TEXTS
CHILD_MODE_REASON_TIME = "childTime"
CHILD_MODE_REASON_HOURS = "childHours"

# longest daily time, and longest time given in one go by an adult, in minutes (24 hours)
MAX_CHILD_MODE_TIME = 1440

# maximum number of things allowed on the home page of a child, and maximum number of children
MAX_CHILD_MODE_ITEMS = 200
MAX_CHILD_MODES = 100

# time left when there is no limit
CHILD_MODE_NO_LIMIT = -1

# days whose daily time is the one of the weekend (0: monday, 6: sunday)
CHILD_MODE_WEEKEND_DAYS = [5, 6]

# folder of the child modes in the folder .senna of the user: all the programs of this user share it
CHILD_MODES_FOLDER_NAME = "childModes"
CHILD_MODES_FILE_NAME = "childModes.sen"
CHILD_MODES_LOG_FILE_NAME = "childModes.log"
```

## timer values

Fichier : [`timerValues.py`](../../globalValues/timerValues.py)

```python
# maximum number of characters of the name of a timer
MAX_TIMER_NAME_LENGTH = 50

# longest duration of a timer, in seconds (24 hours)
MAX_TIMER_DURATION = 86400

# states of a timer
TIMER_STATE_READY = "ready"
TIMER_STATE_RUNNING = "running"
TIMER_STATE_PAUSED = "paused"
TIMER_STATE_FINISHED = "finished"
TIMER_STATES = [TIMER_STATE_READY, TIMER_STATE_RUNNING, TIMER_STATE_PAUSED, TIMER_STATE_FINISHED]

# maximum number of timers kept: a new one is refused
MAX_TIMERS = 30

# title of the notification sent when a timer is finished, its text is the name of the timer
TIMER_FINISHED_TITLE = "Minuteur terminé"

# folder of the timers in the folder .senna of the user: all the programs of this user share it
TIMERS_FOLDER_NAME = "timers"
TIMERS_FILE_NAME = "timers.sen"
TIMERS_LOG_FILE_NAME = "timers.log"
```

## person values

Fichier : [`personValues.py`](../../globalValues/personValues.py)

```python
# maximum number of characters of a name, of a short information (phone, favorite artist...), and of a long one (address, path of the picture)
MAX_PERSON_NAME_LENGTH = 100
MAX_PERSON_TEXT_LENGTH = 200
MAX_PERSON_LONG_TEXT_LENGTH = 1000

# maximum number of contacts, of relations and of preferences of a person, and of values in a list of a preference
MAX_PERSON_CONTACTS = 50
MAX_PERSON_RELATIONS = 200
MAX_PERSON_PREFERENCES = 500
MAX_PERSON_PREFERENCE_VALUES = 100

# link of a person with the house: resident: lives here, relative: family or friend who often comes, guest: comes rarely
PERSON_STATUS_RESIDENT = "resident"
PERSON_STATUS_RELATIVE = "relative"
PERSON_STATUS_GUEST = "guest"
PERSON_STATUSES = {
    PERSON_STATUS_RESIDENT: "Habite ici",
    PERSON_STATUS_RELATIVE: "Proche",
    PERSON_STATUS_GUEST: "Invité"
}

# first year accepted in a birth date, and age of a person whose birth date is not known
MIN_BIRTH_YEAR = 1900
UNKNOWN_AGE = -1

# groups of ages: first age of each one, from the youngest to the oldest
PERSON_AGE_GROUP_CHILD = "child"
PERSON_AGE_GROUP_TEENAGER = "teenager"
PERSON_AGE_GROUP_ADULT = "adult"
PERSON_AGE_GROUPS = {
    PERSON_AGE_GROUP_CHILD: 0,
    PERSON_AGE_GROUP_TEENAGER: 13,
    PERSON_AGE_GROUP_ADULT: 18
}

# contacts proposed by the interface, a program can add others
PERSON_CONTACTS = {
    "phone": "Téléphone",
    "email": "Adresse mail",
    "address": "Adresse",
    "emergency": "À prévenir en cas d'urgence"
}

# relations between two persons: what the other one is for the person. inverse: what the person is for the other one
PERSON_RELATIONS = {
    "partner": {"text": "Conjoint", "inverse": "partner"},
    "parent": {"text": "Parent", "inverse": "child"},
    "child": {"text": "Enfant", "inverse": "parent"},
    "sibling": {"text": "Frère ou soeur", "inverse": "sibling"},
    "grandparent": {"text": "Grand-parent", "inverse": "grandchild"},
    "grandchild": {"text": "Petit-enfant", "inverse": "grandparent"},
    "family": {"text": "Famille", "inverse": "family"},
    "friend": {"text": "Ami", "inverse": "friend"}
}

# informations of a person that a program can ask, in the order shown to the administrator (the preferences are added to them)
# text: text shown, attribute: name of the attribute of Person
PERSON_INFORMATION_BIRTH_DATE = "birthDate"
PERSON_INFORMATION_PICTURE = "picture"
PERSON_INFORMATIONS = {
    "name": {"text": "Nom affiché", "attribute": "personName"},
    "firstName": {"text": "Prénom", "attribute": "personFirstName"},
    "lastName": {"text": "Nom de famille", "attribute": "personLastName"},
    "status": {"text": "Lien avec la maison", "attribute": "personStatus"},
    PERSON_INFORMATION_PICTURE: {"text": "Photo", "attribute": "personPicturePath"},
    "language": {"text": "Langue", "attribute": "personLanguage"},
    "age": {"text": "Âge", "attribute": "personAge"},
    PERSON_INFORMATION_BIRTH_DATE: {"text": "Date de naissance", "attribute": "personBirthDate"},
    "contacts": {"text": "Contacts", "attribute": "personContacts"},
    "relations": {"text": "Famille et amis", "attribute": "personRelations"}
}

# informations never given to another computer: it receives the age in place of the birth date, and it can not open the file of the picture
PERSON_LOCAL_INFORMATIONS = [PERSON_INFORMATION_BIRTH_DATE, PERSON_INFORMATION_PICTURE]

# states of an information of a person, written in an event in place of its value
PERSON_INFORMATION_DEFINED = "defined"
PERSON_INFORMATION_ERASED = "erased"

# kinds of values of a preference
# choice: one of the choices, choices: several of them, texts: list of free texts, time: text like 07:30
PERSON_PREFERENCE_KIND_BOOLEAN = "boolean"
PERSON_PREFERENCE_KIND_NUMBER = "number"
PERSON_PREFERENCE_KIND_TEXT = "text"
PERSON_PREFERENCE_KIND_TEXTS = "texts"
PERSON_PREFERENCE_KIND_TIME = "time"
PERSON_PREFERENCE_KIND_CHOICE = "choice"
PERSON_PREFERENCE_KIND_CHOICES = "choices"
PERSON_PREFERENCE_KINDS = [
    PERSON_PREFERENCE_KIND_BOOLEAN,
    PERSON_PREFERENCE_KIND_NUMBER,
    PERSON_PREFERENCE_KIND_TEXT,
    PERSON_PREFERENCE_KIND_TEXTS,
    PERSON_PREFERENCE_KIND_TIME,
    PERSON_PREFERENCE_KIND_CHOICE,
    PERSON_PREFERENCE_KIND_CHOICES
]

# groups of preferences of the core, in the order shown to the user. A program can write another name of group: it is shown as it is
PERSON_PREFERENCE_GROUPS = {
    "comfort": "Confort",
    "day": "Journée",
    "music": "Musique",
    "films": "Films et séries",
    "games": "Jeux",
    "food": "Alimentation",
    "interface": "Affichage"
}

# preferences of the core: all optional
# text: text shown, group: see above, kind: see above, then choices ({value: text}), minimum, maximum and unit if they are useful
PERSON_PREFERENCES = {
    "dayTemperature": {"text": "Température le jour", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_NUMBER, "minimum": 5, "maximum": 30, "unit": "°C"},
    "nightTemperature": {"text": "Température la nuit", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_NUMBER, "minimum": 5, "maximum": 30, "unit": "°C"},
    "lightBrightness": {"text": "Intensité des lampes", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_NUMBER, "minimum": 0, "maximum": 100, "unit": "%"},
    "lightTone": {"text": "Lumière", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_CHOICE, "choices": {"warm": "Chaude", "neutral": "Neutre", "cold": "Froide"}},
    "lightColor": {"text": "Couleur préférée", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_TEXT},
    "wakeUpTime": {"text": "Lever en semaine", "group": "day", "kind": PERSON_PREFERENCE_KIND_TIME},
    "bedTime": {"text": "Coucher en semaine", "group": "day", "kind": PERSON_PREFERENCE_KIND_TIME},
    "weekendWakeUpTime": {"text": "Lever le week-end", "group": "day", "kind": PERSON_PREFERENCE_KIND_TIME},
    "weekendBedTime": {"text": "Coucher le week-end", "group": "day", "kind": PERSON_PREFERENCE_KIND_TIME},
    "musicStyles": {"text": "Styles de musique", "group": "music", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "musicArtists": {"text": "Artistes préférés", "group": "music", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "musicVolume": {"text": "Volume", "group": "music", "kind": PERSON_PREFERENCE_KIND_NUMBER, "minimum": 0, "maximum": 100, "unit": "%"},
    "filmStyles": {"text": "Genres préférés", "group": "films", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "filmLanguage": {"text": "Langue", "group": "films", "kind": PERSON_PREFERENCE_KIND_CHOICE, "choices": {"translated": "Version française", "original": "Version originale"}},
    "filmSubtitles": {"text": "Sous-titres", "group": "films", "kind": PERSON_PREFERENCE_KIND_BOOLEAN},
    "gameStyles": {"text": "Styles de jeux", "group": "games", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "foodDiets": {"text": "Régimes", "group": "food", "kind": PERSON_PREFERENCE_KIND_CHOICES, "choices": {"vegetarian": "Végétarien", "vegan": "Végan", "noPork": "Sans porc", "noGluten": "Sans gluten", "noLactose": "Sans lactose"}},
    "foodAllergies": {"text": "Allergies", "group": "food", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "foodLikes": {"text": "Plats préférés", "group": "food", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "foodDislikes": {"text": "N'aime pas", "group": "food", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "interfaceTheme": {"text": "Thème", "group": "interface", "kind": PERSON_PREFERENCE_KIND_CHOICE, "choices": {"light": "Clair", "dark": "Sombre", "automatic": "Automatique"}},
    "interfaceTextSize": {"text": "Taille du texte", "group": "interface", "kind": PERSON_PREFERENCE_KIND_CHOICE, "choices": {"small": "Petite", "normal": "Normale", "big": "Grande"}},
    "interfaceNotifications": {"text": "Recevoir les notifications", "group": "interface", "kind": PERSON_PREFERENCE_KIND_BOOLEAN}
}

# maximum number of preferences added by the programs, and of programs which ask informations
MAX_PROGRAMS_PREFERENCES = 1000
MAX_PERSON_AUTHORIZATIONS = 500

# kinds of programs which read the informations of the persons
PERSON_AUTHORIZATION_KIND_APPLICATION = "application"
PERSON_AUTHORIZATION_KIND_MOD = "mod"
PERSON_AUTHORIZATION_KIND_SYSTEM = "system"
PERSON_AUTHORIZATION_KINDS = {
    PERSON_AUTHORIZATION_KIND_APPLICATION: "Appli",
    PERSON_AUTHORIZATION_KIND_MOD: "Mod",
    PERSON_AUTHORIZATION_KIND_SYSTEM: "Système"
}

# states of the access of a program to an information
PERSON_AUTHORIZATION_ASKED = "asked"
PERSON_AUTHORIZATION_ALLOWED = "allowed"
PERSON_AUTHORIZATION_REFUSED = "refused"

# files of the persons, in the folder of the accounts: each one is encrypted with its own key
PERSONS_FILE_NAME = "persons.sen"
PERSON_PREFERENCES_FILE_NAME = "personPreferences.sen"
PERSON_AUTHORIZATIONS_FILE_NAME = "personAuthorizations.sen"
PERSONS_LOG_FILE_NAME = "persons.log"
```

## shortcut values

Fichier : [`shortcutValues.py`](../../globalValues/shortcutValues.py)

```python
# what a shortcut of the task bar opens: a page of the interface, an application of the user, a scenario, or an action of the program
SHORTCUT_KIND_PAGE = "page"
SHORTCUT_KIND_APPLICATION = "application"
SHORTCUT_KIND_SCENARIO = "scenario"
SHORTCUT_KIND_ACTION = "action"
SHORTCUT_KINDS = [SHORTCUT_KIND_PAGE, SHORTCUT_KIND_APPLICATION, SHORTCUT_KIND_SCENARIO, SHORTCUT_KIND_ACTION]

# maximum number of characters of the title, of the target and of the icon of a shortcut
MAX_SHORTCUT_TEXT_LENGTH = 100

# maximum number of shortcuts of a user: more buttons would be too small for a finger
MAX_SHORTCUTS = 12

# folder of the shortcuts in the folder .senna of the user
SHORTCUTS_FOLDER_NAME = "shortcuts"
SHORTCUTS_FILE_NAME = "shortcuts.sen"
SHORTCUTS_LOG_FILE_NAME = "shortcuts.log"

# colors given one after the other to the new shortcuts
SHORTCUT_COLORS = ["#3fa9f5", "#ff6b81", "#8b6cf5", "#2fb67c", "#f2994a", "#e056b3", "#1fb5c9", "#6b7a90"]

# reasons of a failure, written in the subEvent of the errors
SHORTCUT_ALREADY_CHOSEN = "already chosen"
SHORTCUT_BAD_ORDER = "order not conform"
SHORTCUT_NOT_CONFORM = "shortcut not conform"
SHORTCUT_NOT_SAVED = "shortcut not saved"
SHORTCUT_TOO_MANY = "too many shortcuts"
```

## picture values

Fichier : [`pictureValues.py`](../../globalValues/pictureValues.py)

```python
# files accepted as a picture (photos and wallpapers)
PICTURE_EXTENSIONS = [".jpg", ".jpeg", ".png", ".webp", ".bmp"]

# maximum number of pictures read in a folder
MAX_PICTURES = 300

# maximum size in pixels of a side of a picture read by senna: a larger one would fill the memory of a Raspberry Pi
MAX_PICTURE_SIDE = 8192
```

## values of the element which changes the actions of a scenario: ScenarioActionsEditor

Fichier : [`scenarioEditorValues.py`](../../globalValues/scenarioEditorValues.py)

```python
# sizes in pixels: a row of the editor, smallest width of a column
SCENARIO_EDITOR_ROW_HEIGHT = 40
SCENARIO_EDITOR_COLUMN_WIDTH = 120

# maximum number of actions shown together, the next ones are on the next page
SCENARIO_EDITOR_MAX_ACTIONS = 20

# texts shown to the user, a daughter of ScenarioActionsEditor can change them with get_text
SCENARIO_EDITOR_TEXTS = {
    "add": "Ajouter \u00e0 la liste",
    "added": "{} action(s) ajout\u00e9e(s)",
    "chooseAll": "Tout choisir",
    "chooseNothing": "Ne rien choisir",
    "chosen": "{} action(s) choisie(s)",
    "disabled": "{} (d\u00e9sactiv\u00e9e)",
    "help": "Touche les actions \u00e0 enlever ou \u00e0 d\u00e9placer",
    "launchScenario": "Lancer un autre sc\u00e9nario",
    "locked": "Ce sc\u00e9nario ne peut pas \u00eatre chang\u00e9",
    "lower": "Descendre",
    "moved": "{} action(s) d\u00e9plac\u00e9e(s)",
    "newScenario": "Actions du nouveau sc\u00e9nario",
    "next": "Suite",
    "noAction": "Aucune action",
    "notComplete": "Choisis d'abord quoi ajouter",
    "page": "Page {} / {}",
    "previous": "Retour",
    "raise": "Monter",
    "refused": "Changement refus\u00e9",
    "remove": "Enlever",
    "removed": "{} action(s) enlev\u00e9e(s)",
    "running": "Sc\u00e9nario en cours : attends sa fin",
    "scenario": "Actions de \u00ab {} \u00bb",
    "sendNotification": "Envoyer une notification",
    "wait": "Attendre {} s"
}
```

## values of the history of the measures: temperature, humidity, power... kept for draw their curves

Fichier : [`measureHistoryValues.py`](../../globalValues/measureHistoryValues.py)

```python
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
```

## domicile values

Fichier : [`domicileValues.py`](../../globalValues/domicileValues.py)

```python
# maximum number of characters of the name and of the status of a domicile, of the name and of the type of a place
MAX_DOMICILE_NAME_LENGTH = 100

# maximum length, width and height (in meters) of a domicile and of a place: a bigger number is a mistake
MAX_DOMICILE_DIMENSION = 100000

# maximum number of characters of the path of the plan (2D) and of the model (3D) of a domicile and of a place
MAX_DOMICILE_FILE_LENGTH = 200

# status proposed for a domicile: a domicile accepts also an other text, a user or a mod can add its own status
DOMICILE_STATUS_OCCUPIED = "occupied"
DOMICILE_STATUS_EMPTY = "empty"
DOMICILE_STATUS_NIGHT = "night"
DOMICILE_STATUS_HOLIDAY = "holiday"
DOMICILE_STATUSES = [DOMICILE_STATUS_OCCUPIED, DOMICILE_STATUS_EMPTY, DOMICILE_STATUS_NIGHT, DOMICILE_STATUS_HOLIDAY]

# types proposed for a room: a room accepts also an other text, a user or a mod can add its own types
ROOM_TYPE_LIVING_ROOM = "livingRoom"
ROOM_TYPE_DINING_ROOM = "diningRoom"
ROOM_TYPE_KITCHEN = "kitchen"
ROOM_TYPE_PANTRY = "pantry"
ROOM_TYPE_BEDROOM = "bedroom"
ROOM_TYPE_CHILD_BEDROOM = "childBedroom"
ROOM_TYPE_GUEST_BEDROOM = "guestBedroom"
ROOM_TYPE_DRESSING_ROOM = "dressingRoom"
ROOM_TYPE_BATHROOM = "bathroom"
ROOM_TYPE_TOILET = "toilet"
ROOM_TYPE_OFFICE = "office"
ROOM_TYPE_LIBRARY = "library"
ROOM_TYPE_PLAYROOM = "playroom"
ROOM_TYPE_HOME_CINEMA = "homeCinema"
ROOM_TYPE_GYM = "gym"
ROOM_TYPE_ENTRANCE = "entrance"
ROOM_TYPE_HALLWAY = "hallway"
ROOM_TYPE_STAIRS = "stairs"
ROOM_TYPE_LAUNDRY_ROOM = "laundryRoom"
ROOM_TYPE_STORAGE_ROOM = "storageRoom"
ROOM_TYPE_TECHNICAL_ROOM = "technicalRoom"
ROOM_TYPE_WORKSHOP = "workshop"
ROOM_TYPE_CELLAR = "cellar"
ROOM_TYPE_ATTIC = "attic"
ROOM_TYPE_VERANDA = "veranda"
ROOM_TYPE_GARAGE = "garage"
ROOM_TYPES = [ROOM_TYPE_LIVING_ROOM, ROOM_TYPE_DINING_ROOM, ROOM_TYPE_KITCHEN, ROOM_TYPE_PANTRY, ROOM_TYPE_BEDROOM, ROOM_TYPE_CHILD_BEDROOM, ROOM_TYPE_GUEST_BEDROOM, ROOM_TYPE_DRESSING_ROOM, ROOM_TYPE_BATHROOM, ROOM_TYPE_TOILET, ROOM_TYPE_OFFICE, ROOM_TYPE_LIBRARY, ROOM_TYPE_PLAYROOM, ROOM_TYPE_HOME_CINEMA, ROOM_TYPE_GYM, ROOM_TYPE_ENTRANCE, ROOM_TYPE_HALLWAY, ROOM_TYPE_STAIRS, ROOM_TYPE_LAUNDRY_ROOM, ROOM_TYPE_STORAGE_ROOM, ROOM_TYPE_TECHNICAL_ROOM, ROOM_TYPE_WORKSHOP, ROOM_TYPE_CELLAR, ROOM_TYPE_ATTIC, ROOM_TYPE_VERANDA, ROOM_TYPE_GARAGE]

# types proposed for an exterior: an other text is accepted too
EXTERIOR_TYPE_GARDEN = "garden"
EXTERIOR_TYPE_VEGETABLE_GARDEN = "vegetableGarden"
EXTERIOR_TYPE_TERRACE = "terrace"
EXTERIOR_TYPE_BALCONY = "balcony"
EXTERIOR_TYPE_COURTYARD = "courtyard"
EXTERIOR_TYPE_DRIVEWAY = "driveway"
EXTERIOR_TYPE_PARKING = "parking"
EXTERIOR_TYPE_POOL = "pool"
EXTERIOR_TYPE_SHED = "shed"
EXTERIOR_TYPE_GREENHOUSE = "greenhouse"
EXTERIOR_TYPES = [EXTERIOR_TYPE_GARDEN, EXTERIOR_TYPE_VEGETABLE_GARDEN, EXTERIOR_TYPE_TERRACE, EXTERIOR_TYPE_BALCONY, EXTERIOR_TYPE_COURTYARD, EXTERIOR_TYPE_DRIVEWAY, EXTERIOR_TYPE_PARKING, EXTERIOR_TYPE_POOL, EXTERIOR_TYPE_SHED, EXTERIOR_TYPE_GREENHOUSE]

# folder of the domiciles in the folder .senna of the user, with their file and the log of their changes
DOMICILES_FOLDER_NAME = "domiciles"
DOMICILES_FILE_NAME = "domiciles.sen"
DOMICILES_LOG_FILE_NAME = "domiciles.log"
```

## graphic theme values

Fichier : [`graphicThemeValues.py`](../../globalValues/graphicThemeValues.py)

```python
# basic theme of senna: dark background, rounded cards, orange light
BASIC_THEME_NAME = "cards"

GRAPHIC_THEME_COLORS = {
    "background": "#0b0c0f",
    "secondBackground": "#14171c",
    "card": "#24272e",
    "secondCard": "#1a1c21",
    "line": "#343943",
    "text": "#f3f5f7",
    "quietText": "#a2a9b3",
    "accent": "#ff8a3d",
    "accentText": "#101215",
    "secondAccent": "#3fa9f5",
    "track": "#3a3f48",
    "good": "#5fd38d",
    "warning": "#ffc247",
    "error": "#ff7583"
}

# fonts by order of preference: the first one found on the computer is used
GRAPHIC_THEME_FONTS = {
    "text": ["Inter", "Segoe UI", "DejaVu Sans", "Helvetica Neue"],
    "title": ["Inter", "Segoe UI", "DejaVu Sans", "Helvetica Neue"],
    "icon": ["Segoe UI Symbol", "DejaVu Sans", "Apple Symbols"]
}

# sizes in pixels
GRAPHIC_THEME_SIZES = {
    "text": 15,
    "smallText": 13,
    "title": 18,
    "bigText": 36,
    "radius": 20,
    "border": 1,
    "margin": 18,
    "gauge": 13
}

# decorations: soft shadow under the cards, light in the cards, thin border, luminous corners, titles in capital letters
GRAPHIC_THEME_OPTIONS = {
    "shadow": True,
    "light": True,
    "border": False,
    "corners": False,
    "upperTitle": False
}

# percentages from which a gauge takes the warning color, then the error color
GRAPHIC_WARNING_PERCENTAGE = 75
GRAPHIC_ERROR_PERCENTAGE = 90

# themes of senna, chosen by the user: only the values which are different from the basic theme
GRAPHIC_THEMES = {
    BASIC_THEME_NAME: {},
    "light": {
        "themeColors": {
            "background": "#e6e9ee", "secondBackground": "#f4f6f9", "card": "#ffffff", "secondCard": "#f0f2f6", "line": "#cdd3dc",
            "text": "#1a1d23", "quietText": "#565e6b", "accent": "#c2500f", "accentText": "#ffffff", "secondAccent": "#1f6fb5",
            "track": "#d3d8e0", "good": "#1e7d46", "warning": "#946000", "error": "#c22f43"
        }
    },
    "ocean": {
        "themeColors": {
            "background": "#06151f", "secondBackground": "#0b202e", "card": "#12303f", "secondCard": "#0d2634", "line": "#20495c",
            "text": "#eaf6fb", "quietText": "#98b8c6", "accent": "#35c9e8", "accentText": "#04161d", "secondAccent": "#5b9dff", "track": "#254757"
        }
    },
    "forest": {
        "themeColors": {
            "background": "#09130e", "secondBackground": "#101e17", "card": "#1b2f25", "secondCard": "#14241c", "line": "#2d4a3b",
            "text": "#eff7f1", "quietText": "#9fb8aa", "accent": "#7fd65a", "accentText": "#0b1608", "secondAccent": "#e3b341", "track": "#30493c"
        }
    },
    "sunset": {
        "themeColors": {
            "background": "#170d16", "secondBackground": "#241421", "card": "#372032", "secondCard": "#2a1827", "line": "#56344d",
            "text": "#fdf1ee", "quietText": "#c9a9b4", "accent": "#ff8066", "accentText": "#1f0d10", "secondAccent": "#ffb84d", "track": "#543549"
        }
    },
    "lavender": {
        "themeColors": {
            "background": "#100e1b", "secondBackground": "#191629", "card": "#272240", "secondCard": "#1e1a32", "line": "#3d3660",
            "text": "#f3f0fc", "quietText": "#aea6cb", "accent": "#b39bff", "accentText": "#130e24", "secondAccent": "#ff9bd2", "track": "#3f3862"
        }
    },
    "terminal": {
        "themeColors": {
            "background": "#020503", "secondBackground": "#060c08", "card": "#0a140d", "secondCard": "#07100a", "line": "#1f4d2e",
            "text": "#c9f7d5", "quietText": "#7fae8d", "accent": "#3dfc82", "accentText": "#02140a", "secondAccent": "#35e0e0", "track": "#173322"
        },
        "themeFonts": {"text": ["Cascadia Mono", "Consolas", "DejaVu Sans Mono", "Menlo"], "title": ["Cascadia Mono", "Consolas", "DejaVu Sans Mono", "Menlo"]},
        "themeSizes": {"radius": 4},
        "themeOptions": {"shadow": False, "light": False, "border": True, "corners": True, "upperTitle": True}
    },
    "contrast": {
        "themeColors": {
            "background": "#000000", "secondBackground": "#000000", "card": "#0a0a0a", "secondCard": "#000000", "line": "#ffffff",
            "text": "#ffffff", "quietText": "#e0e0e0", "accent": "#ffd500", "accentText": "#000000", "secondAccent": "#4dd2ff", "track": "#4a4a4a"
        },
        "themeSizes": {"text": 17, "smallText": 15, "title": 20, "border": 2},
        "themeOptions": {"shadow": False, "light": False, "border": True}
    }
}

# folder of the themes of the user in the folder .senna: one json file by theme, easy to modify
GRAPHIC_THEMES_FOLDER_NAME = "graphicThemes"
GRAPHIC_THEMES_LOG_FILE_NAME = "graphicThemes.log"

# maximum number of characters of the name of a theme, and maximum number of themes of the user
MAX_GRAPHIC_THEME_NAME_LENGTH = 50
MAX_GRAPHIC_THEMES = 100

# contrast between two colors, from 1 (same color) to 21 (black and white): under these values, a text is hard to read
GRAPHIC_TEXT_CONTRAST = 4.5
GRAPHIC_QUIET_TEXT_CONTRAST = 3

# texts written on a color: the first one on a light color, the second one on a dark color
GRAPHIC_DARK_TEXT_COLOR = "#101215"
GRAPHIC_LIGHT_TEXT_COLOR = "#ffffff"

# percentage of the light kept by the colors of a theme during the night
GRAPHIC_NIGHT_BRIGHTNESS = 55

# colors which must be read on another color of the theme: (color of the text, color behind it, minimum contrast)
GRAPHIC_READABLE_COLORS = [
    ("text", "background", GRAPHIC_TEXT_CONTRAST),
    ("text", "card", GRAPHIC_TEXT_CONTRAST),
    ("text", "secondCard", GRAPHIC_TEXT_CONTRAST),
    ("accentText", "accent", GRAPHIC_QUIET_TEXT_CONTRAST),
    ("quietText", "background", GRAPHIC_QUIET_TEXT_CONTRAST),
    ("quietText", "card", GRAPHIC_QUIET_TEXT_CONTRAST)
]

# reasons of a failure, written in the subEvent of the errors
GRAPHIC_THEME_ALREADY_EXISTS = "name already used"
GRAPHIC_THEME_NOT_CONFORM = "theme not conform"
GRAPHIC_THEME_NOT_SAVED = "theme not saved"
GRAPHIC_THEME_PROTECTED = "theme of senna or of a mod"
GRAPHIC_THEME_TOO_MANY = "too many themes"
```

## touch values

Fichier : [`touchValues.py`](../../globalValues/touchValues.py)

```python
# distance in pixels from which a finger moves: under it, the finger only trembles
TOUCH_MOVEMENT_DISTANCE = 12

# duration in seconds of a long press
TOUCH_LONG_PRESS_DURATION = 0.6

# a swipe is a movement at least this long (in pixels), done in at most this duration (in seconds)
TOUCH_SWIPE_DISTANCE = 60
TOUCH_SWIPE_DURATION = 0.4

# minimum width and height of an element for be touched easily with a finger, in pixels
MINIMUM_TOUCH_SIZE = 44

# gestures given to the elements: the finger arrives, moves, leaves, and the recognized gestures
TOUCH_PRESS = "press"
TOUCH_DRAG = "drag"
TOUCH_RELEASE = "release"
TOUCH_TAP = "tap"
TOUCH_LONG_PRESS = "longPress"
TOUCH_SWIPES = {"left": "swipeLeft", "right": "swipeRight", "up": "swipeUp", "down": "swipeDown"}

# touch interrupted: the finger is used for something else (example: the browser of a visitor scrolls the page), it is given only by QtTool.give_touch
TOUCH_CANCEL = "cancel"
```

## keyboard values (keyboard drawn on a touch screen)

Fichier : [`keyboardValues.py`](../../globalValues/keyboardValues.py)

```python
# when the keyboard appears: alone if the user has no real keyboard (auto), at each field, or never
KEYBOARD_MODE_AUTO = "auto"
KEYBOARD_MODE_ALWAYS = "always"
KEYBOARD_MODE_NEVER = "never"
KEYBOARD_MODES = [KEYBOARD_MODE_AUTO, KEYBOARD_MODE_ALWAYS, KEYBOARD_MODE_NEVER]

# keys which write nothing: each one does a work
KEYBOARD_KEY_SHIFT = "shift"
KEYBOARD_KEY_ERASE = "erase"
KEYBOARD_KEY_RETURN = "return"
KEYBOARD_KEY_HIDE = "hide"
KEYBOARD_KEY_SPACE = "space"
KEYBOARD_ACTIONS = [KEYBOARD_KEY_SHIFT, KEYBOARD_KEY_ERASE, KEYBOARD_KEY_RETURN, KEYBOARD_KEY_HIDE, KEYBOARD_KEY_SPACE]

# pages of a keyboard: a key with the name of a page shows it
KEYBOARD_PAGE_LETTERS = "letters"
KEYBOARD_PAGE_SYMBOLS = "symbols"
KEYBOARD_PAGE_NUMBERS = "numbers"
KEYBOARD_PAGES = [KEYBOARD_PAGE_LETTERS, KEYBOARD_PAGE_SYMBOLS, KEYBOARD_PAGE_NUMBERS]

# last row of the letters, and the pages shared by all the keyboards: each row is a list of keys
KEYBOARD_LAST_ROW = [KEYBOARD_PAGE_SYMBOLS, KEYBOARD_KEY_HIDE, ",", KEYBOARD_KEY_SPACE, ".", "-", KEYBOARD_KEY_RETURN]
KEYBOARD_SYMBOLS_ROWS = [
    ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
    ["é", "è", "à", "ç", "ù", "@", "#", "&", "_", "*"],
    ["\"", "'", "(", ")", "[", "]", "{", "}", "<", ">"],
    ["!", "?", ":", ";", "+", "=", "/", "\\", "%", KEYBOARD_KEY_ERASE],
    [KEYBOARD_PAGE_LETTERS, KEYBOARD_KEY_HIDE, "€", KEYBOARD_KEY_SPACE, "$", "|", KEYBOARD_KEY_RETURN]
]
KEYBOARD_NUMBERS_ROWS = [
    ["1", "2", "3", KEYBOARD_KEY_ERASE],
    ["4", "5", "6", "-"],
    ["7", "8", "9", "."],
    [KEYBOARD_PAGE_LETTERS, "0", KEYBOARD_KEY_HIDE, KEYBOARD_KEY_RETURN]
]

# keyboards of senna: a mod or a program can add its own with KeyboardTool.add_layout
KEYBOARD_LAYOUTS = {
    "azerty": {
        KEYBOARD_PAGE_LETTERS: [
            ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
            ["a", "z", "e", "r", "t", "y", "u", "i", "o", "p"],
            ["q", "s", "d", "f", "g", "h", "j", "k", "l", "m"],
            [KEYBOARD_KEY_SHIFT, "w", "x", "c", "v", "b", "n", "'", KEYBOARD_KEY_ERASE],
            KEYBOARD_LAST_ROW
        ],
        KEYBOARD_PAGE_SYMBOLS: KEYBOARD_SYMBOLS_ROWS,
        KEYBOARD_PAGE_NUMBERS: KEYBOARD_NUMBERS_ROWS
    },
    "qwerty": {
        KEYBOARD_PAGE_LETTERS: [
            ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
            ["q", "w", "e", "r", "t", "y", "u", "i", "o", "p"],
            ["a", "s", "d", "f", "g", "h", "j", "k", "l", "'"],
            [KEYBOARD_KEY_SHIFT, "z", "x", "c", "v", "b", "n", "m", KEYBOARD_KEY_ERASE],
            KEYBOARD_LAST_ROW
        ],
        KEYBOARD_PAGE_SYMBOLS: KEYBOARD_SYMBOLS_ROWS,
        KEYBOARD_PAGE_NUMBERS: KEYBOARD_NUMBERS_ROWS
    },
    "qwertz": {
        KEYBOARD_PAGE_LETTERS: [
            ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "ß"],
            ["q", "w", "e", "r", "t", "z", "u", "i", "o", "p", "ü"],
            ["a", "s", "d", "f", "g", "h", "j", "k", "l", "ö", "ä"],
            [KEYBOARD_KEY_SHIFT, "y", "x", "c", "v", "b", "n", "m", "'", KEYBOARD_KEY_ERASE],
            KEYBOARD_LAST_ROW
        ],
        KEYBOARD_PAGE_SYMBOLS: KEYBOARD_SYMBOLS_ROWS,
        KEYBOARD_PAGE_NUMBERS: KEYBOARD_NUMBERS_ROWS
    }
}

# keyboard used for each language, the other languages use the last one
KEYBOARD_LANGUAGES = {"fr": "azerty", "de": "qwertz", "en": "qwerty"}
KEYBOARD_BASIC_LAYOUT = "qwerty"

# characters shown when the finger stays on a key
KEYBOARD_ACCENTS = {
    "a": ["à", "â", "ä", "á", "ã", "å", "æ"],
    "c": ["ç"],
    "e": ["é", "è", "ê", "ë"],
    "i": ["î", "ï", "í", "ì"],
    "n": ["ñ"],
    "o": ["ô", "ö", "ó", "ò", "õ", "ø", "œ"],
    "s": ["ß"],
    "u": ["ù", "û", "ü", "ú"],
    "y": ["ÿ", "ý"],
    "'": ["’", "\"", "«", "»"],
    ".": ["…", ":", ";", "!", "?"],
    "-": ["_", "–", "+", "/"],
    "$": ["€", "£", "¥"]
}

# texts and icons of the keys which write nothing, and width of a key compared to a letter
KEYBOARD_KEYS_TEXTS = {KEYBOARD_KEY_SPACE: "espace", KEYBOARD_KEY_RETURN: "OK", KEYBOARD_PAGE_LETTERS: "abc", KEYBOARD_PAGE_SYMBOLS: "#+=", KEYBOARD_PAGE_NUMBERS: "123"}
KEYBOARD_KEYS_ICONS = {KEYBOARD_KEY_SHIFT: "arrow-big-up", KEYBOARD_KEY_ERASE: "delete", KEYBOARD_KEY_HIDE: "chevron-down"}
KEYBOARD_KEYS_WIDTHS = {KEYBOARD_KEY_SPACE: 4, KEYBOARD_KEY_SHIFT: 1.5, KEYBOARD_KEY_ERASE: 1.5, KEYBOARD_KEY_RETURN: 2, KEYBOARD_PAGE_LETTERS: 1.5, KEYBOARD_PAGE_SYMBOLS: 1.5}

# limits of a keyboard: rows of a page, keys of a row, characters written by a key, letters of its name
MAX_KEYBOARD_ROWS = 8
MAX_KEYBOARD_KEYS = 20
MAX_KEYBOARD_KEY_LENGTH = 20
MAX_KEYBOARD_NAME_LENGTH = 50

# rows of a PIN pad
PIN_PAD_ROWS = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"], [KEYBOARD_KEY_ERASE, "0", KEYBOARD_KEY_RETURN]]

# sizes in pixels: height of a row, space between two keys, biggest width of the keys; and biggest part of the height of the window (0 to 1)
KEYBOARD_ROW_HEIGHT = 54
KEYBOARD_KEY_SPACE_SIZE = 6
KEYBOARD_MAXIMUM_WIDTH = 1000
KEYBOARD_MAXIMUM_HEIGHT = 0.55

# seconds between two characters erased when the finger stays on the key, and between two touches of the shift key which keep the capital letters
KEYBOARD_ERASE_INTERVAL = 0.08
KEYBOARD_SHIFT_DOUBLE_TOUCH = 0.4

# space in pixels kept between the field and the keyboard
KEYBOARD_FIELD_MARGIN = 12

# arrows of a real keyboard, given to the window: see set_arrow_method of the GraphicWindow
ARROW_LEFT = "left"
ARROW_RIGHT = "right"
ARROW_UP = "up"
ARROW_DOWN = "down"
ARROWS = [ARROW_LEFT, ARROW_RIGHT, ARROW_UP, ARROW_DOWN]
```

## network values

Fichier : [`networkValues.py`](../../globalValues/networkValues.py)

```python
# port which is not known, and highest port accepted by the computers
UNKNOWN_NETWORK_PORT = -1
MAX_NETWORK_PORT = 65535

# address of the computer itself: a program which listens on it is not visible from the other computers
LOCAL_NETWORK_ADDRESS = "127.0.0.1"

# maximum number of characters of the name of a computer on a network
MAX_HOST_LENGTH = 253

# maximum durations (in seconds) of the network operations: connect to a computer, wait for a connection or for a data, transmit a data already started
NETWORK_CONNECTION_TIMEOUT = 5.0
NETWORK_WAIT_TIMEOUT = 10.0
NETWORK_TRANSFER_TIMEOUT = 10.0

# biggest duration (in seconds) accepted by the network operations: one day
MAX_NETWORK_TIMEOUT = 86400

# each data is sent after its size, written on 4 bytes: the receiver knows where the data ends
NETWORK_SIZE_LENGTH = 4

# maximum size (in bytes) of a data: 1 MB, a bigger one is refused before it is received
MAX_NETWORK_DATA_SIZE = 1048576

# number of connections which can wait to be accepted
MAX_WAITING_CONNECTIONS = 16

# a silent connection is checked by the computer: after 30 seconds of silence, 3 checks are done, one every 10 seconds
NETWORK_KEEPALIVE_DELAY = 30
NETWORK_KEEPALIVE_INTERVAL = 10
NETWORK_KEEPALIVE_COUNT = 3

# results of a try of connection
NETWORK_CONNECTED = "connected"
NETWORK_REFUSED = "refused"
NETWORK_TIMEOUT = "timeout"
NETWORK_UNREACHABLE = "unreachable"
NETWORK_UNKNOWN_HOST = "unknownHost"

# response time of a computer which is not known: a real duration is never negative
UNKNOWN_RESPONSE_TIME = -1.0
```

## message values

Fichier : [`messageValues.py`](../../globalValues/messageValues.py)

```python
# algorithm used for sign the messages, and number of characters of a signature
MESSAGE_SIGNATURE_ALGORITHM = "sha256"
MESSAGE_SIGNATURE_LENGTH = 64

# size (in bytes) of the secret keys created by the core: a key created is a text of 64 characters
SECRET_KEY_SIZE = 32

# minimum number of characters of a secret key: a short key can be guessed
MIN_SECRET_KEY_LENGTH = 32

# maximum age (in seconds) of a received message: an older one could be an old message sent again by somebody else
# the clocks of two computers never give exactly the same hour: 5 minutes allow a small difference
MAX_MESSAGE_AGE = 300.0
```

## bus values

Fichier : [`busValues.py`](../../globalValues/busValues.py)

```python
# maximum number of elements which wait for a subscriber: over it, the new ones are lost for this subscriber (never for the other ones)
MAX_BUS_WAITING_ELEMENTS = 1000

# highest value accepted for this maximum: without limit, a blocked subscriber could fill the memory of a Raspberry Pi
BUS_WAITING_ELEMENTS_LIMIT = 100000

# part of the maximum under which the waiting list must come back before a new alert: without it, there would be an alert for each lost element
BUS_OVERLOAD_END_PART = 0.5

# maximum duration (in seconds) given to the subscribers for finish their work when a bus is stopped
BUS_STOP_TIMEOUT = 10

# number of uuid of events kept by an event bus: an event already received is not given a second time
MAX_BUS_EVENT_UUIDS = 2000

# names of the buses of a program, see create_core_manager of BusManager
EVENT_BUS = "events"
ERROR_BUS = "errors"
USER_BUS = "users"
DEVICE_BUS = "devices"
DOMICILE_BUS = "domiciles"
SCENARIO_BUS = "scenarios"
APPLICATION_BUS = "applications"
SYSTEM_BUS = "system"
NETWORK_BUS = "network"
NOTIFICATION_BUS = "notifications"

# classes of events accepted by each of these buses, [] for accept all the events
# (names and not classes: the core can be used without the home automation. The daughters of a class are accepted with it)
CORE_BUSES_CLASSES = {
    EVENT_BUS: [],
    ERROR_BUS: ["Error"],
    USER_BUS: ["UserEvent", "UserRightEvent", "ShortcutEvent"],
    DEVICE_BUS: ["HomeAutomationDeviceEvent", "HomeAutomationDeviceValueEvent", "ProtocolEvent", "ProtocolDeviceEvent"],
    DOMICILE_BUS: ["DomicileEvent", "PlaceEvent"],
    SCENARIO_BUS: ["ScenarioEvent", "ProgrammedTaskEvent"],
    APPLICATION_BUS: ["ApplicationEvent", "InterfaceEvent", "ModEvent", "GraphicThemeEvent"],
    SYSTEM_BUS: ["SystemEvent", "SystemComponentEvent", "SystemMonitorEvent", "ProcessEvent"],
    NETWORK_BUS: ["NetworkServerEvent", "NetworkClientEvent", "ServerClientEvent", "MessageEvent", "HostEvent", "HostPairingEvent"],
    NOTIFICATION_BUS: ["NotificationEvent", "NoteEvent", "TimerEvent", "BackupEvent", "ChildModeEvent"]
}

# name of the subscriber which sends the shared events to the other computers, see NetworkEventBus
NETWORK_BUS_SUBSCRIBER = "network"

# events never sent to the other computers: they are created by the sending itself, each sending would start another one without end
NETWORK_BUS_REFUSED_CLASSES = ["MessageEvent", "NetworkServerEvent", "NetworkClientEvent", "ServerClientEvent"]

# reasons of a failure, written in the subEvent or in the routingReason of the events
BUS_ALREADY_STARTED = "already started"
BUS_BAD_SUBSCRIBER = "subscriber not conform"
BUS_BAD_TIMEOUT = "timeout not conform"
BUS_DUPLICATED_NAME = "name already used"
BUS_LOCKED = "locked class"
BUS_NO_SUBSCRIBER = "no interested subscriber"
BUS_NOT_STARTED = "not started"
BUS_NOT_WANTED = "not wanted by the subscriber"
BUS_TOO_LONG = "a subscriber is still working"
BUS_TOO_MANY_ELEMENTS = "too many waiting elements"
BUS_UNKNOWN_NAME = "unknown name"
BUS_WORK_IN_PROGRESS = "the last work is not finished"
```

## encryption values

Fichier : [`encryptionValues.py`](../../globalValues/encryptionValues.py)

```python
# first bytes of an encrypted data: they say that senna encrypted it, and with which method (another number for another method)
ENCRYPTION_MARK = b"SEN1"

# size (in bytes) of the random number used only once, written at the beginning of each encrypted data
ENCRYPTION_NONCE_LENGTH = 12

# size (in bytes) of the proof written at the end of each encrypted data: it shows if something was changed
ENCRYPTION_TAG_LENGTH = 16

# size (in bytes) of the key used for encrypt, created from the secret key
ENCRYPTION_KEY_LENGTH = 32

# text mixed with the secret key: the key which encrypts is never the key which signs the messages
ENCRYPTION_KEY_PURPOSE = b"senna encryption"
```

## secret key values

Fichier : [`secretKeyValues.py`](../../globalValues/secretKeyValues.py)

```python
# folder and file which contain the secret key, in the home folder of the user: the same place for all the programs of a computer, never in the folder of the code
SECRET_KEY_DIRECTORY_NAME = ".senna"
SECRET_KEY_FILE_NAME = "secret.key"

# maximum size (in bytes) of a secret key file: a bigger file is not a secret key, it is not read
MAX_SECRET_KEY_FILE_SIZE = 4096

# size (in bytes) of the fingerprint of a secret key, and number of characters of its groups: 3F2A-91BC-04D7-E85C
SECRET_KEY_FINGERPRINT_LENGTH = 8
SECRET_KEY_FINGERPRINT_GROUP = 4

# text mixed with the secret key: the fingerprint is never a part of a key used for encrypt or sign
SECRET_KEY_FINGERPRINT_PURPOSE = b"senna fingerprint"

# permissions (Linux and macOS): only the user can read and write the file, and open its folder
SECRET_KEY_FILE_PERMISSIONS = 0o600
SECRET_KEY_DIRECTORY_PERMISSIONS = 0o700

# keep only the permissions given to the other users (Linux and macOS)
OTHER_USERS_PERMISSIONS_MASK = 0o077

# short names given by Windows to the accounts which can always read all the files: system, administrators, first administrator
# OW (owner): the user who has created the file
WINDOWS_TRUSTED_ACCOUNTS = ["SY", "BA", "LA", "OW"]

# numbers awaited by the security functions of Windows
WINDOWS_TOKEN_QUERY = 0x0008
WINDOWS_TOKEN_USER = 1
WINDOWS_FILE_OBJECT = 1
WINDOWS_OWNER_INFORMATION = 0x00000001
WINDOWS_PERMISSIONS_INFORMATION = 0x00000004
WINDOWS_PROTECTED_PERMISSIONS_INFORMATION = 0x80000000
```

## network server values

Fichier : [`networkServerValues.py`](../../globalValues/networkServerValues.py)

```python
# port listened by a network server if no other one is chosen
NETWORK_SERVER_PORT = 25050

# maximum number of connections accepted at the same time by a network server
MAX_NETWORK_SERVER_CLIENTS = 32

# maximum number of characters of the name of a program on the network
MAX_NETWORK_NAME_LENGTH = 100

# duration (in seconds) given to a new client for send its first message: after it, its connection is closed
NETWORK_IDENTIFICATION_TIMEOUT = 10.0

# duration (in seconds) between two looks at the stop request of a network server when nobody connects
NETWORK_SERVER_LISTEN_INTERVAL = 0.5

# very short pause (in seconds) of a network server after a wait without result: the processor is never overloaded
NETWORK_SERVER_PAUSE = 0.05

# maximum duration (in seconds) given to the messages in progress for end when a network server is stopped
NETWORK_SERVER_STOP_TIMEOUT = 15

# a message signed before the start of the server is refused, with a small margin (in seconds) for the clocks
NETWORK_SERVER_START_MARGIN = 1.0

# subjects of the messages used by the network classes: a client gives its name, the server accepts it, an event is sent
CLIENT_IDENTIFICATION_SUBJECT = "clientIdentification"
CLIENT_ACCEPTED_SUBJECT = "clientAccepted"
NETWORK_EVENT_SUBJECT = "event"
```

## network client values

Fichier : [`networkClientValues.py`](../../globalValues/networkClientValues.py)

```python
# duration (in seconds) before a new try when the server does not answer or when the connection is lost: it is doubled at each try, up to the maximum
NETWORK_CLIENT_FIRST_DELAY = 1.0
NETWORK_CLIENT_MAX_DELAY = 30.0

# duration (in seconds) between two looks at the connection when a program waits for it
NETWORK_CLIENT_CHECK_INTERVAL = 0.05

# maximum duration (in seconds) given to the message in progress for end when a network client is stopped
NETWORK_CLIENT_STOP_TIMEOUT = 15

# a message signed before the start of the client is refused, with a small margin (in seconds) for the clocks
NETWORK_CLIENT_START_MARGIN = 1.0
```

## network discovery values

Fichier : [`networkDiscoveryValues.py`](../../globalValues/networkDiscoveryValues.py)

```python
# port on which the programs which use senna announce themselves, all the computers of the network receive the announcement
NETWORK_DISCOVERY_PORT = 25051

# duration (in seconds) between two announcements of a program
NETWORK_ANNOUNCEMENT_INTERVAL = 3.0

# maximum size (in bytes) of an announcement: it must stay in only one packet of the network
MAX_NETWORK_ANNOUNCEMENT_SIZE = 1400

# text written in each announcement: a message of another part of senna is never taken for an announcement
NETWORK_ANNOUNCEMENT_MARK = "sennaAnnouncement"

# duration (in seconds) of a search of the programs: two announcements can arrive, only one lost is not a problem
NETWORK_DISCOVERY_DURATION = 7.0

# address used by a server for listen on all the network cards of its computer
ALL_NETWORK_ADDRESSES = "0.0.0.0"

# roles of a program found on the network, a mod can choose another one
SENNA_HOST_SERVER = "server"
SENNA_HOST_CLIENT = "client"

# port used for wake up the computers of the network: nothing listens on it, only the reaction of the network card is useful
NETWORK_SEARCH_PORT = 9

# maximum number of addresses tried on a network: on a bigger one, only the 256 addresses around this computer are tried
MAX_SEARCHED_ADDRESSES = 512

# the addresses are tried by groups, with a short pause (in seconds) between them: the network is not overloaded
NETWORK_SEARCH_GROUP_SIZE = 32
NETWORK_SEARCH_PAUSE = 0.02

# duration (in seconds) given to the computers for answer to the search
NETWORK_SEARCH_DELAY = 3.0

# maximum duration (in seconds) of the command which gives the computers seen by the network card (Windows and macOS)
NETWORK_COMMAND_TIMEOUT = 10

# maximum duration (in seconds) of the search of the names of the computers, and number of names searched at the same time
NETWORK_NAMES_TIMEOUT = 5.0
MAX_NAME_SEARCHES = 16

# duration (in seconds) between two searches of the other computers by a network monitor
EXTERNAL_HOST_SEARCH_INTERVAL = 60.0

# duration (in seconds) without sign after which a computer is lost: 5 announcements for a program, about 5 searches for another computer (a phone often sleeps)
SENNA_HOST_LOST_DELAY = 15.0
EXTERNAL_HOST_LOST_DELAY = 300.0
```

## host pairing values

Fichier : [`hostPairingValues.py`](../../globalValues/hostPairingValues.py)

```python
# port listened by a new computer which waits for the secret key
HOST_PAIRING_PORT = 25052

# role of a new computer found on the network: it does not have the secret key yet
SENNA_HOST_WAITING = "waiting"

# texts written in the data which are not encrypted: a data of another part of senna is never taken for a pairing
HOST_PAIRING_ANNOUNCEMENT_MARK = "sennaPairingAnnouncement1"
HOST_PAIRING_HELLO_MARK = "sennaPairingHello1"

# characters of a pairing code: the ones which look alike are missing (0 and O, 1, I and L, U and V)
PAIRING_CODE_CHARACTERS = "23456789ABCDEFGHJKMNPQRSTVWXYZ"

# number of characters of a pairing code, and size of its groups: K7QF-M2XA-9TRW
# 12 characters: more than 500 million billion codes, a computer which listens to the network can not try all of them
PAIRING_CODE_LENGTH = 12
PAIRING_CODE_GROUP = 4

# size (in bytes) of a public key: number given to the other computer for create a key known only by the two
PAIRING_PUBLIC_KEY_LENGTH = 32

# size (in bytes) of the key which encrypts the pairing, and text mixed with it: it is never a key used elsewhere
PAIRING_KEY_LENGTH = 32
PAIRING_KEY_PURPOSE = b"senna host pairing"

# cost of the try of a code: about 32 MB of memory and a fraction of second, a program which tries codes is very slow
PAIRING_CODE_COST = 32768
PAIRING_CODE_BLOCK_SIZE = 8
PAIRING_CODE_PARALLELISM = 1

# maximum size (in bytes) of a data of the pairing: a bigger one is refused before it is received
MAX_HOST_PAIRING_DATA_SIZE = 8192

# steps of a pairing, in order: each encrypted data says its step, a data copied from another step is refused
HOST_PAIRING_STEP_CENTRAL = "centralKnowsTheCode"
HOST_PAIRING_STEP_NEW_HOST = "newHostKnowsTheCode"
HOST_PAIRING_STEP_SECRET_KEY = "secretKey"
HOST_PAIRING_STEP_SAVED = "secretKeySaved"
HOST_PAIRING_STEP_NOT_SAVED = "secretKeyNotSaved"

# answer of the new computer to a bad code, it is not encrypted: the two computers have no common key
HOST_PAIRING_REFUSED_ANSWER = b"refused"

# maximum duration (in seconds) of the wait of a new computer: after it, its code does not work anymore
HOST_PAIRING_DURATION = 600

# maximum duration (in seconds) of the wait of each data of the pairing
HOST_PAIRING_TIMEOUT = 15.0

# duration (in seconds) between two looks at the stop request of a new computer when nobody connects
HOST_PAIRING_LISTEN_INTERVAL = 0.5

# maximum duration (in seconds) given to the pairing in progress for end when the wait is stopped
HOST_PAIRING_STOP_TIMEOUT = 20

# number of bad codes after which a new computer stops to wait
MAX_REFUSED_PAIRING_CODES = 5

# maximum number of new computers given by a search: a program which sends false announcements can not fill the memory
MAX_WAITING_HOSTS = 32

# reasons of a failed pairing, written in the subEvent of the errors
HOST_PAIRING_ALREADY_STARTED = "already started"
HOST_PAIRING_BAD_CODE = "code not conform"
HOST_PAIRING_CODE_REFUSED = "code refused"
HOST_PAIRING_KEY_EXISTS = "secret key already present"
HOST_PAIRING_KEY_MISSING = "no secret key on this computer"
HOST_PAIRING_KEY_NOT_SAVED = "secret key not saved"
HOST_PAIRING_LOCKED = "locked class"
HOST_PAIRING_NO_ANSWER = "no answer"
HOST_PAIRING_NO_NAME = "pairing without name"
HOST_PAIRING_NOT_CONFORM = "value not conform"
HOST_PAIRING_NOT_CONFIRMED = "secret key sent but not confirmed"
HOST_PAIRING_PORT_NOT_OPENED = "port not opened"
HOST_PAIRING_TOO_MANY_CODES = "too many refused codes"
HOST_PAIRING_TOO_LONG = "nobody gave the code in time"
HOST_PAIRING_UNREACHABLE = "computer not reachable"

# number of tries of the code in the terminal
MAX_PAIRING_CODE_TRIES = 3

# answers accepted for a yes in the terminal
HOST_PAIRING_YES_ANSWERS = ["o", "oui", "y", "yes"]

# texts of pairingLauncher.py
HOST_PAIRING_CONSOLE_TEXTS = {
    "address": "Adresse affichée sur le nouveau Raspberry (vide pour arrêter) : ",
    "badCode": "Ce code n'a pas la bonne forme : 12 lettres et chiffres, exemple K7QF-M2XA-9TRW.",
    "choice": "Numéro de la machine à ajouter (vide pour arrêter) : ",
    "code": "Code affiché sur {} (vide pour arrêter) : ",
    "createKey": "Cet ordinateur n'a pas encore de clé secrète. Est-ce bien la machine centrale de senna, et faut-il créer la clé ? (o/n) : ",
    "failed": "L'ajout a échoué : {}",
    "fingerprint": "Empreinte de la clé : {} (elle doit être la même sur les deux machines)",
    "help": "Commandes : pairingLauncher.py wait (sur le nouveau Raspberry), pairingLauncher.py add (sur la machine centrale)",
    "host": "{}. {} ({})",
    "noHost": "Aucun nouveau Raspberry trouvé. Vérifie que pairingLauncher.py wait tourne dessus, sur le même réseau.",
    "paired": "C'est fait : {} est relié.",
    "searching": "Recherche des nouveaux Raspberry...",
    "stopped": "Arrêté.",
    "unreadableKey": "La clé secrète de cet ordinateur ne peut pas être lue : vérifie le fichier .senna/secret.key.",
    "waiting": "{} attend la machine centrale (adresse : {}).\nSur la machine centrale, lance : python pairingLauncher.py add",
    "waitingCode": "Code à taper là-bas : {}\nIl est valable {} minutes, une seule fois. Ne le donne à personne."
}

# explanations of the reasons, for the user
HOST_PAIRING_FAILURE_TEXTS = {
    HOST_PAIRING_BAD_CODE: "le code n'a pas la bonne forme.",
    HOST_PAIRING_CODE_REFUSED: "le code n'est pas le bon.",
    HOST_PAIRING_KEY_EXISTS: "cet ordinateur a déjà une clé secrète, elle n'est jamais remplacée (ses fichiers chiffrés ne pourraient plus être lus).",
    HOST_PAIRING_KEY_MISSING: "cet ordinateur n'a pas de clé secrète à envoyer.",
    HOST_PAIRING_KEY_NOT_SAVED: "le nouveau Raspberry n'a pas pu enregistrer la clé.",
    HOST_PAIRING_NO_ANSWER: "l'autre machine ne répond pas comme prévu. Vérifie qu'elle attend toujours et qu'elle a la même version de senna.",
    HOST_PAIRING_NOT_CONFIRMED: "la clé est partie, mais l'autre machine n'a pas confirmé. Regarde ce qu'elle affiche.",
    HOST_PAIRING_PORT_NOT_OPENED: "le port est déjà utilisé, un autre ajout est peut-être en cours sur cet ordinateur.",
    HOST_PAIRING_TOO_MANY_CODES: "trop de mauvais codes. Si ce n'était pas toi, quelqu'un d'autre essaie sur ton réseau. Relance pour avoir un nouveau code.",
    HOST_PAIRING_TOO_LONG: "personne n'a donné le code à temps. Relance pour avoir un nouveau code.",
    HOST_PAIRING_UNREACHABLE: "la machine est introuvable à cette adresse."
}
```

## web values: applications shown in a browser

Fichier : [`webValues.py`](../../globalValues/webValues.py)

```python
# folder of the web application, in the folder .senna of the user
WEB_FOLDER_NAME = "web"

# files of its data folder: fingerprint of the password, and certificate of the https
WEB_PASSWORD_FILE_NAME = "webPassword.json"
WEB_CERTIFICATE_FILE_NAME = "webCertificate.pem"

# only the user can read these files (windows: the folder of the user already protects them)
WEB_FILE_PERMISSIONS = 0o600

# program of the folder launchers which shows an application to a visitor
WEB_WINDOW_LAUNCHER_FILE_NAME = "webWindowLauncher.py"

# value given to webWindowLauncher.py in place of the checksum of an application: it shows the home page of senna
WEB_HOME_MARK = "home"

# value given in place of it: the file which opens the graphic interface of a system follows, its window is shown in the browser
WEB_INTERFACE_MARK = "interface"

# variables of the environment read by Qt, and variable which keeps their values for the programs started from a window of a visitor
WEB_QT_VARIABLES = ["QT_QPA_PLATFORM", "QT_SCALE_FACTOR"]
WEB_ENVIRONMENT_VARIABLE = "SENNA_WEB_ENVIRONMENT"

# page given to the browser, next to the class WebServer
WEB_PAGE_FILE_NAME = "webPage.html"

# port of the server, and addresses listened: only this computer, or all the network of the house
WEB_PORT = 8443
WEB_LOCAL_ADDRESS = "127.0.0.1"
WEB_HOUSE_ADDRESS = "0.0.0.0"

# password created by senna: groups of characters easy to write on a phone, and smallest length of a password chosen by the user
WEB_PASSWORD_GROUPS = 4
WEB_PASSWORD_GROUP_SIZE = 2
WEB_PASSWORD_MINIMUM_LENGTH = 10
WEB_PASSWORD_MAXIMUM_LENGTH = 200

# work asked to the computer for each password (scrypt): a stolen file does not give the password
WEB_PASSWORD_SALT_SIZE = 16
WEB_PASSWORD_COST = 16384
WEB_PASSWORD_BLOCK_SIZE = 8

# after this number of wrong passwords, the address must wait (duration in seconds)
WEB_MAX_FAILURES = 5
WEB_FAILURES_PAUSE = 60

# session: the browser does not ask again the password during this duration (in seconds)
WEB_SESSION_SIZE = 32
WEB_SESSION_DURATION = 43200
MAX_WEB_SESSIONS = 100

# life of the certificate, and remaining life which asks a new one (in days)
WEB_CERTIFICATE_DURATION = 397
WEB_CERTIFICATE_MINIMUM_DURATION = 30

# maximum number of visitors at the same time (the home page, then one application on top of it: about 100 MB each)
MAX_WEB_VISITORS = 4

# durations in seconds: wait of an answer of the visitor, end of its window, end of the server
WEB_ANSWER_TIMEOUT = 60
WEB_WINDOW_STOP_TIMEOUT = 5
WEB_STOP_TIMEOUT = 10

# maximum sizes in bytes: message of the browser, message between the server and the window (64 MB: a whole picture)
MAX_WEB_MESSAGE_SIZE = 10000
MAX_WEB_WINDOW_MESSAGE_SIZE = 67108864

# highest number of a text sent by a browser, see read_window_message of the WebTool
MAX_WEB_REVISION = 1000000000

# size of the windows: smallest and biggest, in pixels, and biggest precision of the screen
WEB_MINIMUM_SIZE = 240
WEB_MAXIMUM_WIDTH = 2560
WEB_MAXIMUM_HEIGHT = 1600
WEB_MAXIMUM_PIXEL_RATIO = 2.0

# highest page drawn for a visitor, in pixels: its browser scrolls it alone, the rest of a higher page can not be seen
WEB_MAXIMUM_PAGE_HEIGHT = 8000

# pictures: the window is compared by squares (in pixels), quality from 0 to 100, duration in seconds between two pictures,
# and number of pictures sent before the answer of the browser (a slow phone receives fewer pictures, never late ones)
WEB_SQUARE_SIZE = 64
WEB_PICTURE_QUALITY = 88
WEB_PICTURE_INTERVAL = 0.016
MAX_WEB_WAITING_PICTURES = 2

# first byte of a message of the window: a picture, a text in json for the browser, or a request in json for the server
WEB_PICTURE_MARK = b"P"
WEB_TEXT_MARK = b"T"
WEB_REQUEST_MARK = b"R"

# mark of the page: true if the visitors have accounts, the page then also asks their name
WEB_ACCOUNTS_MARK = b'data-accounts="false"'
WEB_ACCOUNTS_IN_USE_MARK = b'data-accounts="true"'

# mark of the page replaced by the colors of the theme: the login looks like the interface opened after it
WEB_COLORS_MARK = b"/*colors*/"
WEB_PAGE_COLORS = ["background", "secondBackground", "card", "line", "text", "quietText", "accent", "accentText", "error"]

# duration in seconds between two checks of the account of a visitor who uses a window
WEB_SESSION_CHECK_INTERVAL = 5

# longest movement of the wheel of a mouse in one message, in pixels
WEB_MAXIMUM_WHEEL_MOVEMENT = 3000

# messages shown in the browser
WEB_TEXTS = {
    "accountsUnavailable": "Les comptes ne peuvent pas \u00eatre lus, regarde l'accueil de senna.",
    "badLogin": "Nom ou mot de passe incorrect.",
    "badPassword": "Mot de passe incorrect.",
    "loggedOut": "Tu es d\u00e9connect\u00e9.",
    "noAccount": "Cr\u00e9e d'abord un compte sur l'\u00e9cran de la machine.",
    "notAllowed": "Un invit\u00e9 ne peut pas ouvrir les applis.",
    "sessionEnded": "Donne encore ton mot de passe.",
    "tooManyFailures": "Trop d'essais, attends {} s.",
    "tooManyVisitors": "Trop de fen\u00eatres ouvertes en m\u00eame temps.",
    "unknownApplication": "Cette appli n'existe pas, ou n'est pas autoris\u00e9e.",
    "windowFailed": "Cette appli n'a pas de fen\u00eatre, ou elle s'est arr\u00eat\u00e9e."
}
```

## storage values

Fichier : [`storageValues.py`](../../globalValues/storageValues.py)

```python
# extension of the key which encrypts a file of elements (beside it), and of the file which forbids two changes at the same time
STORAGE_KEY_EXTENSION = ".key"
STORAGE_LOCK_EXTENSION = ".lock"

# maximum duration (in seconds) of the wait for the change of another program, and pause between two tries
STORAGE_LOCK_TIMEOUT = 5.0
STORAGE_LOCK_INTERVAL = 0.02

# duration (in seconds) of the tries of a reading or of a writing: Windows refuses them while another program uses the file
STORAGE_READ_DURATION = 0.2
```

## monitor values

Fichier : [`monitorValues.py`](../../globalValues/monitorValues.py)

```python
# duration (in seconds) between two checks of a monitor
MONITOR_INTERVAL = 5.0

# maximum duration (in seconds) given to the check in progress for end when a monitor is stopped
MONITOR_STOP_TIMEOUT = 10

# duration (in seconds) between two looks at the keyboard when a program waits for the end of a monitor: ctrl+c still works
MONITOR_WAIT_INTERVAL = 0.5

# a program which crashes again and again is given up: 5 restarts are accepted during 10 minutes
MAX_PROCESS_RESTARTS = 5
PROCESS_RESTART_PERIOD = 600.0

# states of a program watched by a process monitor
PROCESS_WAITING = "waiting"
PROCESS_RUNNING = "running"
PROCESS_CRASHED = "crashed"
PROCESS_STOPPED = "stopped"
PROCESS_ABANDONED = "abandoned"

# limits of the alerts of a system monitor: an alert starts over the limit and ends under the normal limit
# usage in %, temperature in degrees Celsius (a Raspberry Pi slows down by itself from 80)
PROCESSOR_USAGE_LIMIT = 90.0
PROCESSOR_USAGE_NORMAL_LIMIT = 80.0
PROCESSOR_TEMPERATURE_LIMIT = 75.0
PROCESSOR_TEMPERATURE_NORMAL_LIMIT = 70.0
RAM_USAGE_LIMIT = 90.0
RAM_USAGE_NORMAL_LIMIT = 85.0
RAM_FULL_LIMIT = 99.0
STOCKAGE_USAGE_LIMIT = 90.0
STOCKAGE_USAGE_NORMAL_LIMIT = 85.0
STOCKAGE_FULL_LIMIT = 99.0

# duration (in seconds) of the overload of the processor before the alert: a short peak is normal
PROCESSOR_OVERLOAD_DURATION = 60.0

# names of the alerts of a system monitor, the path of the stockage is added after the two last ones
PROCESSOR_USAGE_ALERT = "processorUsage"
PROCESSOR_TEMPERATURE_ALERT = "processorTemperature"
RAM_USAGE_ALERT = "ramUsage"
RAM_FULL_ALERT = "ramFull"
STOCKAGE_USAGE_ALERT = "stockageUsage"
STOCKAGE_FULL_ALERT = "stockageFull"

# duration (in seconds) between two checks of a network monitor
NETWORK_MONITOR_INTERVAL = 10.0

# number of bad checks which must follow each other before an alert about a computer: only one lost answer is normal
HOST_FAILURE_LIMIT = 3

# limits (in seconds) of the response time of a computer: it is slow over the limit and normal again under the normal limit
HOST_SLOW_LIMIT = 0.5
HOST_SLOW_NORMAL_LIMIT = 0.3

# maximum number of computers checked at the same time by a network monitor
MAX_HOST_CHECKS = 16

# states of a computer watched by a network monitor
HOST_UNKNOWN = "unknown"
HOST_REACHABLE = "reachable"
HOST_SLOW = "slow"
HOST_UNREACHABLE = "unreachable"
HOST_STATES = [HOST_UNKNOWN, HOST_REACHABLE, HOST_SLOW, HOST_UNREACHABLE]

# effect of a value on its alert
ALERT_STARTED = "started"
ALERT_ENDED = "ended"
ALERT_UNCHANGED = "unchanged"

# the same error which comes back again and again gives an alert: 5 times during 10 minutes
MAX_REPEATED_ERRORS = 5
REPEATED_ERROR_PERIOD = 600.0

# too many events of the same source give an alert: 300 events during 1 minute
MAX_SOURCE_EVENTS = 300
SOURCE_EVENT_PERIOD = 60.0

# duration (in seconds) after which an error not treated (see treat of Event) gives an alert, 0: not checked
UNTREATED_ERROR_DELAY = 0.0

# duration (in seconds) without any event after which a source watched by an event monitor is silent
SOURCE_SILENCE_DURATION = 300.0

# maximum number of elements kept by an event monitor: its memory never grows without end
MAX_WATCHED_EVENT_NAMES = 1000
MAX_UNTREATED_ERRORS = 1000
MAX_RECEIVED_EVENT_UUIDS = 1000
MAX_KEPT_EVENT_TIMES = 10000

# name under which the events are counted when too many different names are already known
OTHER_EVENT_NAMES = "others"

# names of the alerts of an event monitor, the name of the event and the one of its source are added after
REPEATED_ERROR_ALERT = "repeatedError"
EVENT_FLOOD_ALERT = "eventFlood"
SILENT_SOURCE_ALERT = "silentSource"
UNTREATED_ERROR_ALERT = "untreatedError"
```

## user values

Fichier : [`userValues.py`](../../globalValues/userValues.py)

```python
# categories of users: names of the classes, a category has all the rights of its mothers
# User: common to all, Invited: guest, SuperUser: person who lives in the house, Admin: SuperUser who manages senna
USER_CATEGORY_BASIC = "User"
USER_CATEGORY_INVITED = "Invited"
USER_CATEGORY_SUPER_USER = "SuperUser"
USER_CATEGORY_ADMIN = "Admin"

# categories proposed for a new account
USER_CATEGORIES = [USER_CATEGORY_INVITED, USER_CATEGORY_SUPER_USER, USER_CATEGORY_ADMIN]

# maximum number of characters of the name of an account
MAX_USER_NAME_LENGTH = 32

# number of characters of a password: a longer text is refused before any work
MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 128

# number of digits of a PIN code: it only gives back a locked session, never a new one
MIN_PIN_LENGTH = 4
MAX_PIN_LENGTH = 8

# number of wrong PIN codes accepted one after the other: the password is then needed
MAX_PIN_ERRORS = 5

# fingerprint of a password (scrypt): slow on purpose, somebody who steals the accounts can only try few passwords by second
# cost 2 ** 15, 8 blocks: 32 MB of memory, 3 passes. A new account uses these values, the old ones keep their own until the next login
PASSWORD_HASH_NAME = "scrypt"
PASSWORD_HASH_COST = 15
PASSWORD_HASH_BLOCKS = 8
PASSWORD_HASH_PASSES = 3
PASSWORD_HASH_LENGTH = 32
PASSWORD_SALT_LENGTH = 16

# biggest values accepted in a fingerprint read in a file: a modified file can not block the computer
MAX_PASSWORD_HASH_COST = 17
MAX_PASSWORD_HASH_BLOCKS = 16
MAX_PASSWORD_HASH_PASSES = 8
MAX_PASSWORD_HASH_MEMORY = 300 * 1024 * 1024

# size (in bytes) of the token of a session: nobody can guess it
USER_SESSION_TOKEN_SIZE = 32

# maximum number of characters of a received token, and of the address of a visitor
MAX_USER_TOKEN_LENGTH = 200
MAX_USER_ADDRESS_LENGTH = 200

# life (in seconds) of a session: 12 hours, or 30 days if the user wants to stay connected
USER_SESSION_DURATION = 12 * 3600
USER_LONG_SESSION_DURATION = 30 * 24 * 3600

# number of wrong passwords accepted before a pause: for one name from one address, for all the names from one address, for one name from all the addresses
MAX_LOGIN_ERRORS = 5
MAX_ADDRESS_LOGIN_ERRORS = 20
MAX_NAME_LOGIN_ERRORS = 50

# pause (in seconds) after too many wrong passwords: it is doubled at each new error, until its maximum
LOGIN_PAUSE_DURATION = 60
MAX_LOGIN_PAUSE_DURATION = 3600

# duration (in seconds) after which the old wrong passwords are forgotten, and maximum number of names and addresses watched
LOGIN_ERRORS_DURATION = 2 * 3600
MAX_LOGIN_ERRORS_RECORDS = 10000

# folder of the accounts in the folder .senna of the user, with their file and the key which encrypts it
USERS_FOLDER_NAME = "users"
USERS_FILE_NAME = "users.sen"
USERS_KEY_FILE_NAME = "users.key"
USERS_LOG_FILE_NAME = "users.log"
USERS_LOCK_EXTENSION = ".lock"

# duration (in seconds) given to another program for end its own change of the accounts, and between two tries
USERS_LOCK_TIMEOUT = 5.0
USERS_LOCK_INTERVAL = 0.02

# duration (in seconds) of the tries for read the file of the accounts
USERS_READ_DURATION = 0.2

# messages used by the other programs for ask a login to homeAutomationSystem
USER_REQUEST_SUBJECT = "userRequest"
USER_ANSWER_SUBJECT = "userAnswer"

# duration (in seconds) given to homeAutomationSystem for answer, and maximum number of requests which wait
USER_REQUEST_TIMEOUT = 15.0
MAX_USER_REQUESTS = 64

# texts of the management of the accounts in a terminal (see UserConsole)
USER_CONSOLE_TEXTS = {
    "badPassword": "Mot de passe trop court, ou les deux textes sont différents.",
    "category": "Catégorie ({}) : ",
    "failed": "Refusé : vérifie le nom, la catégorie et le mot de passe.",
    "firstUser": "Aucun compte : crée le premier administrateur.",
    "help": "Commandes : userLauncher.py, userLauncher.py create, userLauncher.py password NOM",
    "name": "Nom : ",
    "password": "Mot de passe ({} caractères ou plus, il ne s'affiche pas) : ",
    "passwordAgain": "Encore une fois : ",
    "systemFailed": "Le mot de passe de cet ordinateur n'est pas utilisable ici : choisis-en un pour senna.",
    "systemPassword": "Mot de passe de {} sur cet ordinateur (il ne s'affiche pas, vide pour en choisir un autre) : ",
    "unavailable": "Les comptes ne peuvent pas être lus : vérifie le dossier .senna/users.",
    "user": "- {} ({})"
}

# check of the password of the session of the computer (linux and macOS: PAM, windows: LogonUserW)
# libraries and services of PAM tried one after the other, answers of PAM: success, wrong password
PAM_LIBRARIES = ["libpam.so.0", "/usr/lib/libpam.2.dylib"]
PAM_SERVICES_FOLDER = "/etc/pam.d"
PAM_SERVICES = ["login", "checkpw", "common-auth", "system-auth"]
PAM_SUCCESS_CODE = 0
PAM_WRONG_PASSWORD_CODE = 7
PAM_HIDDEN_QUESTION = 1

# LogonUserW: a login "by the network" does not open a session, and answer of windows for a wrong password
WINDOWS_LOGON_NETWORK = 3
WINDOWS_LOGON_PROVIDER = 0
WINDOWS_WRONG_PASSWORD_CODE = 1326

# link of an account with a person, written in the events
USER_PERSON_LINKED = "linked"
USER_PERSON_UNLINKED = "unlinked"
```

## user right values

Fichier : [`userRightValues.py`](../../globalValues/userRightValues.py)

```python
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_ALARM
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_DOOR_OPENING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_GATE_OPENING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_HEATING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_LIGHTING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_LOCKING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_SHUTTER
from globalValues.userValues import USER_CATEGORY_INVITED
from globalValues.userValues import USER_CATEGORY_SUPER_USER

# maximum number of characters of the name of a right, and of its text shown to the administrator
MAX_USER_RIGHT_NAME_LENGTH = 100
MAX_USER_RIGHT_TEXT_LENGTH = 100

# ages proposed to the administrator for a right (0: everybody), and biggest one accepted
USER_RIGHTS_AGES = [0, 6, 8, 10, 12, 14, 16, 18]
MAX_USER_RIGHT_MINIMUM_AGE = 150

# maximum number of rights changed for one account
MAX_CHANGED_USER_RIGHTS = 500

# domicile: what a user can see and control
USER_RIGHT_SEE_MEASURES = "seeMeasures"
USER_RIGHT_CONTROL_LIGHTS = "controlLights"
USER_RIGHT_CONTROL_SHUTTERS = "controlShutters"
USER_RIGHT_CONTROL_HEATING = "controlHeating"
USER_RIGHT_CONTROL_DEVICES = "controlDevices"
USER_RIGHT_OPEN_DOORS = "openDoors"
USER_RIGHT_CONTROL_ALARM = "controlAlarm"
USER_RIGHT_LAUNCH_SCENARIOS = "launchScenarios"

# domicile: what a user can change
USER_RIGHT_MANAGE_SCENARIOS = "manageScenarios"
USER_RIGHT_MANAGE_PROGRAMMED_TASKS = "manageProgrammedTasks"
USER_RIGHT_MANAGE_DEVICES = "manageDevices"

# home page of senna
USER_RIGHT_USE_APPLICATIONS = "useApplications"
USER_RIGHT_CUSTOMIZE_HOME = "customizeHome"
USER_RIGHT_SEE_NOTIFICATIONS = "seeNotifications"
USER_RIGHT_ERASE_NOTIFICATIONS = "eraseNotifications"
USER_RIGHT_WRITE_NOTES = "writeNotes"
USER_RIGHT_USE_TIMERS = "useTimers"
USER_RIGHT_CHANGE_SETTINGS = "changeSettings"

# reserved to the administrators: who can add a program or change the accounts could give itself all the other rights
USER_RIGHT_MANAGE_APPLICATIONS = "manageApplications"
USER_RIGHT_MANAGE_MODS = "manageMods"
USER_RIGHT_MANAGE_USERS = "manageUsers"

# pages of the graphic interface: a user sees a page if it has one of these rights (a page which is not here: everybody)
HOME_PAGES_RIGHTS = {
    "applications": [USER_RIGHT_USE_APPLICATIONS, USER_RIGHT_MANAGE_APPLICATIONS],
    "application": [USER_RIGHT_USE_APPLICATIONS, USER_RIGHT_MANAGE_APPLICATIONS],
    "notifications": [USER_RIGHT_SEE_NOTIFICATIONS],
    "notification": [USER_RIGHT_SEE_NOTIFICATIONS],
    "widgets": [USER_RIGHT_CUSTOMIZE_HOME],
    "mods": [USER_RIGHT_MANAGE_MODS],
    "users": [USER_RIGHT_MANAGE_USERS],
    "user": [USER_RIGHT_MANAGE_USERS],
    "userRights": [USER_RIGHT_MANAGE_USERS],
    "persons": [USER_RIGHT_MANAGE_USERS],
    "person": [USER_RIGHT_MANAGE_USERS],
    "personRelations": [USER_RIGHT_MANAGE_USERS],
    "personAuthorizations": [USER_RIGHT_MANAGE_USERS],
    "rightsAges": [USER_RIGHT_MANAGE_USERS]
}

# rights of the core, in the order shown to the administrator
# text: text shown, categories: categories which have the right by default (with their daughters, an administrator has all the rights)
# minimumAge can be added: age needed for have the right, 0 or nothing for everybody. The administrator can choose another one in the interface
USER_RIGHTS = {
    USER_RIGHT_SEE_MEASURES: {"text": "Voir les mesures", "categories": [USER_CATEGORY_INVITED, USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_LIGHTS: {"text": "Commander les lampes", "categories": [USER_CATEGORY_INVITED, USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_SHUTTERS: {"text": "Commander les volets", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_HEATING: {"text": "Régler le chauffage", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_DEVICES: {"text": "Commander les autres appareils", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_OPEN_DOORS: {"text": "Ouvrir portes et portails", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_ALARM: {"text": "Commander l'alarme", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_LAUNCH_SCENARIOS: {"text": "Lancer un scénario", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_MANAGE_SCENARIOS: {"text": "Modifier les scénarios", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_MANAGE_PROGRAMMED_TASKS: {"text": "Modifier les tâches programmées", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_MANAGE_DEVICES: {"text": "Ajouter et régler les appareils", "categories": []},
    USER_RIGHT_USE_APPLICATIONS: {"text": "Lancer les applis", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CUSTOMIZE_HOME: {"text": "Choisir les widgets et l'affichage", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_SEE_NOTIFICATIONS: {"text": "Voir les notifications", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_ERASE_NOTIFICATIONS: {"text": "Effacer toutes les notifications", "categories": []},
    USER_RIGHT_WRITE_NOTES: {"text": "Écrire les notes et les courses", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_USE_TIMERS: {"text": "Utiliser les minuteurs", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CHANGE_SETTINGS: {"text": "Changer les réglages", "categories": []},
    USER_RIGHT_MANAGE_APPLICATIONS: {"text": "Ajouter et autoriser les applis", "categories": []},
    USER_RIGHT_MANAGE_MODS: {"text": "Ajouter et autoriser les mods", "categories": []},
    USER_RIGHT_MANAGE_USERS: {"text": "Gérer les comptes", "categories": []}
}
USER_RIGHTS_FOR_ADMIN = [USER_RIGHT_MANAGE_APPLICATIONS, USER_RIGHT_MANAGE_MODS, USER_RIGHT_MANAGE_USERS]

# rights needed for give an order to a device: an order without precise role can touch all the devices, it needs all of them
USER_RIGHTS_OF_CONTROL = [USER_RIGHT_CONTROL_LIGHTS, USER_RIGHT_CONTROL_SHUTTERS, USER_RIGHT_CONTROL_HEATING, USER_RIGHT_CONTROL_DEVICES, USER_RIGHT_OPEN_DOORS, USER_RIGHT_CONTROL_ALARM]

# right needed by the role of a device (any other role: USER_RIGHT_CONTROL_DEVICES)
HOME_AUTOMATION_ROLES_RIGHTS = {
    HOME_AUTOMATION_ROLE_LIGHTING: USER_RIGHT_CONTROL_LIGHTS,
    HOME_AUTOMATION_ROLE_SHUTTER: USER_RIGHT_CONTROL_SHUTTERS,
    HOME_AUTOMATION_ROLE_HEATING: USER_RIGHT_CONTROL_HEATING,
    HOME_AUTOMATION_ROLE_DOOR_OPENING: USER_RIGHT_OPEN_DOORS,
    HOME_AUTOMATION_ROLE_GATE_OPENING: USER_RIGHT_OPEN_DOORS,
    HOME_AUTOMATION_ROLE_LOCKING: USER_RIGHT_OPEN_DOORS,
    HOME_AUTOMATION_ROLE_ALARM: USER_RIGHT_CONTROL_ALARM
}

# states of a right of an account: changed by the administrator, or the one of its category
USER_RIGHT_ALLOWED = "allowed"
USER_RIGHT_REFUSED = "refused"
USER_RIGHT_DEFAULT = "default"

# minimum ages chosen by the administrator, and log of the refused rights, in the folder of the accounts
USER_RIGHTS_FILE_NAME = "rights.sen"
USER_RIGHTS_LOG_FILE_NAME = "rights.log"
```
