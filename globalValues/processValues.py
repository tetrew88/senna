"""process values"""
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
