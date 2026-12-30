"""storage values"""
# extension of the key which encrypts a file of elements (beside it), and of the file which forbids two changes at the same time
STORAGE_KEY_EXTENSION = ".key"
STORAGE_LOCK_EXTENSION = ".lock"

# maximum duration (in seconds) of the wait for the change of another program, and pause between two tries
STORAGE_LOCK_TIMEOUT = 5.0
STORAGE_LOCK_INTERVAL = 0.02

# duration (in seconds) of the tries of a reading or of a writing: Windows refuses them while another program uses the file
STORAGE_READ_DURATION = 0.2