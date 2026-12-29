"""log values"""
# levels of the entries of a log, from the least important to the most important
LOG_LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
BASIC_LOG_LEVEL = "INFO"
MINIMUM_LOG_LEVEL = "DEBUG"

# number of old log files kept by the rotation
MAX_LOG_ARCHIVES = 5

# size (in bytes) of the log of a monitor, of a network server or of a network client from which it becomes an archive: 5 MB
MAX_LOG_SIZE = 5242880
