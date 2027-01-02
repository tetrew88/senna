"""note values"""
# maximum number of characters of a note, and of the name of its category or of its author
MAX_NOTE_TEXT_LENGTH = 300
MAX_NOTE_NAME_LENGTH = 50

# categories used by senna (a system or a mod can use its own names)
NOTE_CATEGORY_MEMO = "memo"
NOTE_CATEGORY_SHOPPING = "shopping"
NOTE_CATEGORY_CALENDAR = "calendar"

# states of a note
NOTE_STATE_TO_DO = "toDo"
NOTE_STATE_DONE = "done"
NOTE_STATES = [NOTE_STATE_TO_DO, NOTE_STATE_DONE]

# maximum number of notes kept, all categories together: a new one is refused, nothing is erased alone
MAX_NOTES = 500

# folder of the notes in the folder .senna of the user: all the programs of this user share it
NOTES_FOLDER_NAME = "notes"
NOTES_FILE_NAME = "notes.sen"
NOTES_LOG_FILE_NAME = "notes.log"
