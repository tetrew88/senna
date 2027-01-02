"""extra import"""
import os

"""core imports"""
from globalValues import MAX_NOTES
from globalValues import NOTE_CATEGORY_MEMO
from globalValues import NOTES_FILE_NAME
from globalValues import NOTES_LOG_FILE_NAME
from classes.notes.note import Note
from classes.storages.sharedElementManager import *

"""basic values"""
BASIC_DESCRIPTION = "instance of note manager"
BASIC_CLASS_DESCRIPTION = "class which keeps and shares the notes of the inhabitants: memos, shopping list, lines of the calendar"

class NoteManager(SharedElementManager):
    """
        class which keeps and shares the notes of the inhabitants: memos, shopping list, lines of the calendar:

            security:
                the text and the author of a note are never in the log, in an event or in an error: only its category is written
                they are in the storage: it must be encrypted

            example:
                manager = NoteManager.create_computer_manager(notesDirectory)

                manager.write_note("Pain", NOTE_CATEGORY_SHOPPING, "tetrew")
                manager.get_notes(NOTE_CATEGORY_SHOPPING)                      # [the note]
                manager.set_note_done(note.uuid)                               # bought
                manager.remove_done_notes(NOTE_CATEGORY_SHOPPING)              # 1: the bought things leave the list

            heritage:
                MainClass
                ElementManager
                SharedElementManager

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                managerName: str
                logFilePath: str

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                manager informations:
                    managerName: name of the manager, written in its log (str)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    managerIsOpen: allow to know if the manager received its storage, see open (bool) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NoteManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NoteManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NoteManager)
                    create_computer_manager: method used by the programs for share the notes kept in a folder of this computer (return: NoteManager)

                methods of the mother:
                    get_element_class: method used for get the class of the elements kept by the manager (its daughters are accepted with it) (return: class)
                    get_max_elements_count: method used for get the maximum number of notes kept: a new one is refused after it (return: int)
                    check_element_before_adding: method used for check if a note is complete enough to be kept: a note without text is refused (return: bool)

                get methods:
                    get_notes: method used for get the notes, in the order of their creation (return: list(Note))
                    get_notes_to_do: method used for get the notes which are not done (category: "" for all the categories) (return: list(Note))
                    get_note: method used for get a note (return: Note (None if it is unknown))

                writing methods:
                    write_note: method used for create a note and keep it (return: bool (False if a value is not conform or if it can not be saved))
                    add_note: method used for keep a note: all the home pages of the computer show it (return: bool (False if it is not conform, already kept, if there are too many notes, or if it can not be saved))
                    change_note_text: method used for change the text of a note (return: bool)
                    set_note_done: method used for choose if a note is done (return: bool (False if it is unknown or if it can not be saved))
                    write_state: method used by set_note_done for change the note (return: bool)

                removing methods:
                    remove_note: method used for remove a note for everybody (return: bool (False if it is unknown or if the storage can not be written))
                    remove_done_notes: method used for remove all the notes which are done (category: "" for all the categories) (return: int (number of removed notes))

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the category of the note (return: str)
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "NoteManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NoteManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            SharedElementManager.__init__(self,
                                          managerName=managerName,
                                          logFilePath=logFilePath,
                                          id=id,
                                          readOnly=readOnly,
                                          classType=classType,
                                          description=description,
                                          extraData=extraData,
                                          classId=classId,
                                          classLevel=classLevel,
                                          classCode=classCode,
                                          className=className,
                                          isActive=isActive,
                                          instanceVersion=instanceVersion,
                                          classDescription=classDescription,
                                          tags=tags,
                                          sourceName=sourceName,
                                          timeToLive=timeToLive,
                                          priority=priority
                                          )
        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_computer_manager(notesDirectory: str):
        """
            method used by the programs for share the notes kept in a folder of this computer
            (if they can not be read, nothing is kept: see is_available)

                return:
                    NoteManager
        """
        manager = NoteManager(managerName="notes", logFilePath=os.path.join(notesDirectory, NOTES_LOG_FILE_NAME), readOnly=False)
        manager.open_encrypted_storage(os.path.join(notesDirectory, NOTES_FILE_NAME))

        return manager

    ###methods###
    """methods of the mother"""
    def get_element_class(self):
        """
            method used for get the class of the elements kept by the manager (its daughters are accepted with it)

                return:
                    class
        """
        return Note

    def get_max_elements_count(self):
        """
            method used for get the maximum number of notes kept: a new one is refused after it

                return:
                    int
        """
        return MAX_NOTES

    def check_element_before_adding(self, element: Note):
        """
            method used for check if a note is complete enough to be kept: a note without text is refused

                return:
                    bool
        """
        return element.noteText.strip() != ""

    """get methods"""
    def get_notes(self, category: str = "", noteDate: str = ""):
        """
            method used for get the notes, in the order of their creation
                - category: "" for all the categories
                - noteDate: day written like 2019-03-08, "" for all the days

                return:
                    list(Note)
        """
        notes = []

        for note in self.get_elements():
            if category in ("", note.noteCategory) and noteDate in ("", note.noteDate):
                notes.append(note)

        return notes

    def get_notes_to_do(self, category: str = ""):
        """
            method used for get the notes which are not done (category: "" for all the categories)

                return:
                    list(Note)
        """
        return [note for note in self.get_notes(category) if note.is_done() == False]

    def get_note(self, noteUuid: str):
        """
            method used for get a note

                return:
                    Note (None if it is unknown)
        """
        return self.get_element(noteUuid)

    """writing methods"""
    def write_note(self, text: str, category: str = NOTE_CATEGORY_MEMO, author: str = "", noteDate: str = "", timeToLive: int = 0):
        """
            method used for create a note and keep it

                return:
                    bool (False if a value is not conform or if it can not be saved)
        """
        note = None

        try:
            note = Note(noteText=text, noteCategory=category, noteAuthor=author, noteDate=noteDate, timeToLive=timeToLive, readOnly=False)
        except Exception as error:
            # the text of the error is not kept: add_note refuses None
            note = None

        return self.add_note(note)

    def add_note(self, note: Note):
        """
            method used for keep a note: all the home pages of the computer show it

                return:
                    bool (False if it is not conform, already kept, if there are too many notes, or if it can not be saved)
        """
        return self.add_element(note)

    def change_note_text(self, noteUuid: str, text: str):
        """
            method used for change the text of a note

                return:
                    bool
        """
        return self.update_element(noteUuid, {"noteText": text})

    def set_note_done(self, noteUuid: str, isDone: bool = True):
        """
            method used for choose if a note is done

                return:
                    bool (False if it is unknown or if it can not be saved)
        """
        operation = "reopened"

        if isDone == True:
            operation = "completed"

        return self.execute_element_change(noteUuid, operation, "failedChangeState", self.write_state, isDone)

    def write_state(self, note: Note, isDone: bool):
        """
            method used by set_note_done for change the note

                return:
                    bool
        """
        return note.set_done(isDone)

    """removing methods"""
    def remove_note(self, noteUuid: str):
        """
            method used for remove a note for everybody

                return:
                    bool (False if it is unknown or if the storage can not be written)
        """
        return self.remove_element(noteUuid)

    def remove_done_notes(self, category: str = ""):
        """
            method used for remove all the notes which are done (category: "" for all the categories)

                return:
                    int (number of removed notes)
        """
        return self.erase_elements([note for note in self.get_notes(category) if note.is_done()])

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import Note)

                return:
                    dict ({operation: class})
        """
        from classes.events.noteEvents.noteStorageEvents.noteRegistered import NoteRegistered
        from classes.events.noteEvents.noteLifeCycleEvents.noteUpdated import NoteUpdated
        from classes.events.noteEvents.noteStorageEvents.noteUnregistered import NoteUnregistered
        from classes.events.errors.noteErrors.noteStorageErrors.failedRegisterNote import FailedRegisterNote
        from classes.events.errors.noteErrors.noteLifeCycleErrors.failedUpdateNote import FailedUpdateNote
        from classes.events.errors.noteErrors.noteStorageErrors.failedUnregisterNote import FailedUnregisterNote
        from classes.events.errors.noteErrors.noteOperationErrors.noteNotFound import NoteNotFound
        from classes.events.noteEvents.noteOperationEvents.noteCompleted import NoteCompleted
        from classes.events.noteEvents.noteOperationEvents.noteReopened import NoteReopened
        from classes.events.errors.noteErrors.noteStateErrors.failedChangeNoteState import FailedChangeNoteState

        return {
            **SharedElementManager.get_event_classes(self),
            "registered": NoteRegistered,
            "updated": NoteUpdated,
            "unregistered": NoteUnregistered,
            "failedRegister": FailedRegisterNote,
            "failedUpdate": FailedUpdateNote,
            "failedUnregister": FailedUnregisterNote,
            "notFound": NoteNotFound,
            "completed": NoteCompleted,
            "reopened": NoteReopened,
            "failedChangeState": FailedChangeNoteState
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the category of the note
            (never its text or its author: they are private)

                return:
                    str
        """
        text = SharedElementManager.get_event_text(self, event)
        category = getattr(event, "targetNoteCategory", "")

        if category != "":
            text = f"{text} ({category})"

        return text
