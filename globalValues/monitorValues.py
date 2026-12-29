"""monitor values"""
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
