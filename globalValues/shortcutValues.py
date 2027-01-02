"""shortcut values"""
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
