"""programmed task values"""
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

"""cron values"""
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
