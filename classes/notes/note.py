"""core imports"""
from globalValues import MAX_NOTE_NAME_LENGTH
from globalValues import MAX_NOTE_TEXT_LENGTH
from globalValues import NOTE_CATEGORY_MEMO
from globalValues import NOTE_STATE_DONE
from globalValues import NOTE_STATE_TO_DO
from globalValues import NOTE_STATES
from classes.mainClass import *
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of note"
BASIC_CLASS_DESCRIPTION = "class which describes a small text shared by the inhabitants: a memo, something to buy, a line of the calendar..."

class Note(MainClass):
    """
        class which describes a small text shared by the inhabitants: a memo, something to buy, a line of the calendar...:

            it is only the text: NoteManager keeps it and shares it

            security:
                the text and the author are never in the log, in an event or in an error: they are private

            example:
                note = Note(noteText="Pain", noteCategory=NOTE_CATEGORY_SHOPPING, readOnly=False)
                noteManager.add_note(note)

            heritage:
                MainClass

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
                noteText: str
                noteCategory: str
                noteState: str
                noteAuthor: str
                noteDate: str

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

                note informations:
                    noteText: the text, several lines are accepted, a note without text can not be kept (str)
                    noteCategory: list where the note is shown: memo, shopping, calendar, or another name (str)
                    noteState: state of the note, one of NOTE_STATES: toDo, done (str)
                    noteAuthor: name of the user who wrote it, "" if it is unknown (str)
                    noteDate: day of the note in the calendar, written like 2019-03-08, "" for a note without day (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Note)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Note)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Note)
                    check_name_conformity: method used for check if a value can be the name of a category or of an author: a text of 1 to 50 visible characters (return: bool)
                    check_text_conformity: method used for check if a value can be the text of a note: 300 characters maximum, the line breaks are accepted (return: bool)
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))

                check methods:
                    check_noteText_conformity: method used for check the noteText attribute conformity (return: bool)
                    check_noteCategory_conformity: method used for check the noteCategory attribute conformity (return: bool)
                    check_noteState_conformity: method used for check the noteState attribute conformity (return: bool)
                    check_noteAuthor_conformity: method used for check the noteAuthor attribute conformity (return: bool)
                    check_noteDate_conformity: method used for check the noteDate attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                state methods:
                    is_done: method used for know if the note is done: bread bought, letter sent... (return: bool)
                    set_done: method used for choose if the note is done (return: bool (False if the class is locked or if the value is not conform))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, noteText: str = "", noteCategory: str = NOTE_CATEGORY_MEMO, noteState: str = NOTE_STATE_TO_DO, noteAuthor: str = "", noteDate: str = "", id: int = 0, readOnly: bool = True, classType: str = "Note", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Note", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

            if self.check_text_conformity(noteText):
                if self.check_name_conformity(noteCategory):
                    if noteState in NOTE_STATES:
                        if noteAuthor == "" or self.check_name_conformity(noteAuthor):
                            if noteDate == "" or TimeTool.check_date_conformity(noteDate):
                                self._noteText = noteText
                                self._noteCategory = noteCategory
                                self._noteState = noteState
                                self._noteAuthor = noteAuthor
                                self._noteDate = noteDate
                            else:
                                raise TypeError("noteDate must be a day written like 2019-03-08, or """)
                        else:
                            raise TypeError("noteAuthor must be a short text without invisible character")
                    else:
                        raise TypeError("noteState must be one of NOTE_STATES")
                else:
                    raise TypeError("noteCategory must be a short text without invisible character")
            else:
                raise TypeError("noteText must be a text of 300 characters maximum")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a category or of an author: a text of 1 to 50 visible characters
            (the category is written in the log: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_NOTE_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_text_conformity(text):
        """
            method used for check if a value can be the text of a note: 300 characters maximum, the line breaks are accepted

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(text, str) and len(text) <= MAX_NOTE_TEXT_LENGTH

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event
            (written again by a daughter or a mod which has another private information)

                return:
                    list(str)
        """
        return ["noteText", "noteAuthor"]

    ###Properties###
    @property
    def noteText(self):
        return self._noteText

    @noteText.setter
    def noteText(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._noteText = value
                self.update_update_informations()
            else:
                raise TypeError("noteText must be a text of 300 characters maximum")
        else:
            raise PermissionError("readOnly class")

    @property
    def noteCategory(self):
        return self._noteCategory

    @noteCategory.setter
    def noteCategory(self, value):
        if self.readOnly == False:
            if self.check_name_conformity(value):
                self._noteCategory = value
                self.update_update_informations()
            else:
                raise TypeError("noteCategory must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def noteState(self):
        return self._noteState

    @noteState.setter
    def noteState(self, value):
        if self.readOnly == False:
            if value in NOTE_STATES:
                self._noteState = value
                self.update_update_informations()
            else:
                raise TypeError("noteState must be one of NOTE_STATES")
        else:
            raise PermissionError("readOnly class")

    @property
    def noteAuthor(self):
        return self._noteAuthor

    @noteAuthor.setter
    def noteAuthor(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._noteAuthor = value
                self.update_update_informations()
            else:
                raise TypeError("noteAuthor must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def noteDate(self):
        return self._noteDate

    @noteDate.setter
    def noteDate(self, value):
        if self.readOnly == False:
            if value == "" or TimeTool.check_date_conformity(value):
                self._noteDate = value
                self.update_update_informations()
            else:
                raise TypeError("noteDate must be a day written like 2019-03-08, or """)
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_noteText_conformity(self):
        """
            method used for check the noteText attribute conformity

                return:
                    bool
        """
        noteTextIsConform = False

        if self.check_text_conformity(self.noteText):
            noteTextIsConform = True

        return noteTextIsConform

    def check_noteCategory_conformity(self):
        """
            method used for check the noteCategory attribute conformity

                return:
                    bool
        """
        noteCategoryIsConform = False

        if self.check_name_conformity(self.noteCategory):
            noteCategoryIsConform = True

        return noteCategoryIsConform

    def check_noteState_conformity(self):
        """
            method used for check the noteState attribute conformity

                return:
                    bool
        """
        noteStateIsConform = False

        if self.noteState in NOTE_STATES:
            noteStateIsConform = True

        return noteStateIsConform

    def check_noteAuthor_conformity(self):
        """
            method used for check the noteAuthor attribute conformity

                return:
                    bool
        """
        noteAuthorIsConform = False

        if self.noteAuthor == "" or self.check_name_conformity(self.noteAuthor):
            noteAuthorIsConform = True

        return noteAuthorIsConform

    def check_noteDate_conformity(self):
        """
            method used for check the noteDate attribute conformity

                return:
                    bool
        """
        noteDateIsConform = False

        if self.noteDate == "" or TimeTool.check_date_conformity(self.noteDate):
            noteDateIsConform = True

        return noteDateIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if all([self.check_noteText_conformity(),
                    self.check_noteCategory_conformity(),
                    self.check_noteState_conformity(),
                    self.check_noteAuthor_conformity(),
                    self.check_noteDate_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """state methods"""
    def is_done(self):
        """
            method used for know if the note is done: bread bought, letter sent...

                return:
                    bool
        """
        return self.noteState == NOTE_STATE_DONE

    def set_done(self, isDone: bool = True):
        """
            method used for choose if the note is done
            (see set_note_done of NoteManager for save it)

                return:
                    bool (False if the class is locked or if the value is not conform)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(isDone, bool):
            if isDone:
                self.noteState = NOTE_STATE_DONE
            else:
                self.noteState = NOTE_STATE_TO_DO

            success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in ["noteText", "noteCategory", "noteState", "noteAuthor", "noteDate"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'noteText': self.noteText,
                    'noteCategory': self.noteCategory,
                    'noteState': self.noteState,
                    'noteAuthor': self.noteAuthor,
                    'noteDate': self.noteDate
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.noteText = data['noteText']
                    self.noteCategory = data['noteCategory']
                    self.noteState = data['noteState']
                    self.noteAuthor = data['noteAuthor']
                    self.noteDate = data['noteDate']

                    if MainClass.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                noteText: {self.noteText}\n\
                noteCategory: {self.noteCategory}\n\
                noteState: {self.noteState}\n\
                noteAuthor: {self.noteAuthor}\n\
                noteDate: {self.noteDate}\n")
        else:
            return NOT_CONFORM_TEXT
