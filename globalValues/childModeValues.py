"""child mode values"""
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
