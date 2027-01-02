"""interface values"""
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
