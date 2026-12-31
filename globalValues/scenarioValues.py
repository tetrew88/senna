"""scenario values"""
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

# gap on each side of the wanted value of a place: with 1, a heating wanted at 20 is turned on under 19 and turned off over 21
# (without gap, it would be turned on and off all the time)
SCENARIO_PLACE_GAP = 1
