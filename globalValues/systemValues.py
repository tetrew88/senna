"""system values"""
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
