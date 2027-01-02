"""backup values"""
# maximum number of characters of the name of a backup, of its category or of its owner
MAX_BACKUP_NAME_LENGTH = 50

# longest content of a backup, in characters once written in json
MAX_BACKUP_CONTENT_LENGTH = 1000000

# categories used by senna (a system or a mod can use its own names)
BACKUP_CATEGORY_HOME = "home"

# maximum number of backups kept: after it a new one is refused, nothing chosen by the user is erased alone
MAX_BACKUPS = 200

# number of automatic backups kept for each owner in each category: the oldest ones leave their place
MAX_AUTOMATIC_BACKUPS = 5

# folder of the backups in the folder .senna of the user: all the programs of this user share it
BACKUPS_FOLDER_NAME = "backups"
BACKUPS_FILE_NAME = "backups.sen"
BACKUPS_LOG_FILE_NAME = "backups.log"

# end of the name of an exported file, and number written in it: an older senna refuses a newer file
BACKUP_FILE_EXTENSION = ".senna-backup.json"
BACKUP_FILE_VERSION = 1

# reasons of a refusal, written in the subEvent of the errors
BACKUP_CONTENT_REFUSED = "content refused by the program"
BACKUP_FILE_NOT_READ = "file not readable"
BACKUP_FILE_NOT_WRITTEN = "file not written"
BACKUP_FILE_OTHER_CATEGORY = "file of another category"
