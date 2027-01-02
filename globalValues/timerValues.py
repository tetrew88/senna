"""timer values"""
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
