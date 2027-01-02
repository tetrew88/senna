"""extra import"""
import copy
import json

"""core imports"""
from globalValues import BACKUP_CATEGORY_HOME
from globalValues import MAX_BACKUP_CONTENT_LENGTH
from globalValues import MAX_BACKUP_NAME_LENGTH
from classes.mainClass import *
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of backup"
BASIC_CLASS_DESCRIPTION = "class which describes a copy of the choices of a user at a given date: its home page, the settings of a mod..."

class Backup(MainClass):
    """
        class which describes a copy of the choices of a user at a given date: its home page, the settings of a mod...:

            it is only the copy: BackupManager keeps it, and the program which created the content puts it back

            security:
                the content, the name and the owner are never in the log, in an event or in an error: they are private
                never put a password or a key in the content: it can be exported in a readable file

            example:
                backup = Backup(backupName="Avant Noël", backupContent={"items": ["widget:clock"]}, readOnly=False)
                backupManager.add_backup(backup)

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
                backupName: str
                backupCategory: str
                backupOwner: str
                backupDate: str
                backupIsAutomatic: bool
                backupContent: dict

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

                backup informations:
                    backupName: name chosen by the user, "" for a backup without name (str)
                    backupCategory: what was copied: home, or the name chosen by a system or a mod (str)
                    backupOwner: name of the user whose choices were copied, "" if they are for everybody (str)
                    backupDate: date of the copy, in UTC (str), "" if it is unknown (str)
                    backupIsAutomatic: allow to know if senna created it alone: the oldest automatic ones are erased (bool)
                    backupContent: the copied choices (dict)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Backup)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Backup)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Backup)
                    check_name_conformity: method used for check if a value can be the name of a backup, of a category or of an owner: a text of 1 to 50 visible characters (return: bool)
                    check_content_conformity: method used for check if a value can be the content of a backup: a dict which is the same after a writing in json (return: bool)
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))

                check methods:
                    check_backupName_conformity: method used for check the backupName attribute conformity (return: bool)
                    check_backupCategory_conformity: method used for check the backupCategory attribute conformity (return: bool)
                    check_backupOwner_conformity: method used for check the backupOwner attribute conformity (return: bool)
                    check_backupDate_conformity: method used for check the backupDate attribute conformity (return: bool)
                    check_backupIsAutomatic_conformity: method used for check the backupIsAutomatic attribute conformity (return: bool)
                    check_backupContent_conformity: method used for check the backupContent attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                content methods:
                    get_content_copy: method used for get the copied choices: the backup does not change if the program modifies what it receives (return: dict)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, backupName: str = "", backupCategory: str = BACKUP_CATEGORY_HOME, backupOwner: str = "", backupDate: str = "", backupIsAutomatic: bool = False, backupContent: dict = None, id: int = 0, readOnly: bool = True, classType: str = "Backup", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Backup", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        # a dict by default would be shared by all the backups
        if backupContent is None:
            backupContent = {}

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

            if backupName == "" or self.check_name_conformity(backupName):
                if self.check_name_conformity(backupCategory):
                    if backupOwner == "" or self.check_name_conformity(backupOwner):
                        if backupDate == "" or TimeTool.check_iso_format_conformity(backupDate):
                            if MainClass.check_attribute_type_conformity(backupIsAutomatic, bool):
                                if self.check_content_conformity(backupContent):
                                    self._backupName = backupName
                                    self._backupCategory = backupCategory
                                    self._backupOwner = backupOwner
                                    self._backupDate = backupDate
                                    self._backupIsAutomatic = backupIsAutomatic
                                    self._backupContent = backupContent
                                else:
                                    raise TypeError("backupContent must be a dict which can be written in json, not too long")
                            else:
                                raise TypeError("backupIsAutomatic must be bool")
                        else:
                            raise TypeError("backupDate must be an iso text, or """)
                    else:
                        raise TypeError("backupOwner must be a short text without invisible character")
                else:
                    raise TypeError("backupCategory must be a short text without invisible character")
            else:
                raise TypeError("backupName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a backup, of a category or of an owner: a text of 1 to 50 visible characters
            (the category is written in the log: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_BACKUP_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_content_conformity(content):
        """
            method used for check if a value can be the content of a backup: a dict which is the same after a writing in json

                return:
                    bool
        """
        contentIsConform = False

        if MainClass.check_attribute_type_conformity(content, dict):
            try:
                text = json.dumps(content, allow_nan=False)
                contentIsConform = len(text) <= MAX_BACKUP_CONTENT_LENGTH and json.loads(text) == content
            except (TypeError, ValueError, RecursionError) as error:
                contentIsConform = False

        return contentIsConform

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event
            (written again by a daughter or a mod which has another private information)

                return:
                    list(str)
        """
        return ["backupName", "backupOwner", "backupContent"]

    ###Properties###
    @property
    def backupName(self):
        return self._backupName

    @backupName.setter
    def backupName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._backupName = value
                self.update_update_informations()
            else:
                raise TypeError("backupName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def backupCategory(self):
        return self._backupCategory

    @backupCategory.setter
    def backupCategory(self, value):
        if self.readOnly == False:
            if self.check_name_conformity(value):
                self._backupCategory = value
                self.update_update_informations()
            else:
                raise TypeError("backupCategory must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def backupOwner(self):
        return self._backupOwner

    @backupOwner.setter
    def backupOwner(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._backupOwner = value
                self.update_update_informations()
            else:
                raise TypeError("backupOwner must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def backupDate(self):
        return self._backupDate

    @backupDate.setter
    def backupDate(self, value):
        if self.readOnly == False:
            if value == "" or TimeTool.check_iso_format_conformity(value):
                self._backupDate = value
                self.update_update_informations()
            else:
                raise TypeError("backupDate must be an iso text, or """)
        else:
            raise PermissionError("readOnly class")

    @property
    def backupIsAutomatic(self):
        return self._backupIsAutomatic

    @backupIsAutomatic.setter
    def backupIsAutomatic(self, value):
        if self.readOnly == False:
            if MainClass.check_attribute_type_conformity(value, bool):
                self._backupIsAutomatic = value
                self.update_update_informations()
            else:
                raise TypeError("backupIsAutomatic must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def backupContent(self):
        return self._backupContent

    @backupContent.setter
    def backupContent(self, value):
        if self.readOnly == False:
            if self.check_content_conformity(value):
                self._backupContent = value
                self.update_update_informations()
            else:
                raise TypeError("backupContent must be a dict which can be written in json, not too long")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_backupName_conformity(self):
        """
            method used for check the backupName attribute conformity

                return:
                    bool
        """
        backupNameIsConform = False

        if self.backupName == "" or self.check_name_conformity(self.backupName):
            backupNameIsConform = True

        return backupNameIsConform

    def check_backupCategory_conformity(self):
        """
            method used for check the backupCategory attribute conformity

                return:
                    bool
        """
        backupCategoryIsConform = False

        if self.check_name_conformity(self.backupCategory):
            backupCategoryIsConform = True

        return backupCategoryIsConform

    def check_backupOwner_conformity(self):
        """
            method used for check the backupOwner attribute conformity

                return:
                    bool
        """
        backupOwnerIsConform = False

        if self.backupOwner == "" or self.check_name_conformity(self.backupOwner):
            backupOwnerIsConform = True

        return backupOwnerIsConform

    def check_backupDate_conformity(self):
        """
            method used for check the backupDate attribute conformity

                return:
                    bool
        """
        backupDateIsConform = False

        if self.backupDate == "" or TimeTool.check_iso_format_conformity(self.backupDate):
            backupDateIsConform = True

        return backupDateIsConform

    def check_backupIsAutomatic_conformity(self):
        """
            method used for check the backupIsAutomatic attribute conformity

                return:
                    bool
        """
        backupIsAutomaticIsConform = False

        if MainClass.check_attribute_type_conformity(self.backupIsAutomatic, bool):
            backupIsAutomaticIsConform = True

        return backupIsAutomaticIsConform

    def check_backupContent_conformity(self):
        """
            method used for check the backupContent attribute conformity

                return:
                    bool
        """
        backupContentIsConform = False

        if self.check_content_conformity(self.backupContent):
            backupContentIsConform = True

        return backupContentIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if all([self.check_backupName_conformity(),
                    self.check_backupCategory_conformity(),
                    self.check_backupOwner_conformity(),
                    self.check_backupDate_conformity(),
                    self.check_backupIsAutomatic_conformity(),
                    self.check_backupContent_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """content methods"""
    def get_content_copy(self):
        """
            method used for get the copied choices: the backup does not change if the program modifies what it receives

                return:
                    dict
        """
        return copy.deepcopy(self.backupContent)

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
                for key in ["backupName", "backupCategory", "backupOwner", "backupDate", "backupIsAutomatic", "backupContent"]:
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
                    'backupName': self.backupName,
                    'backupCategory': self.backupCategory,
                    'backupOwner': self.backupOwner,
                    'backupDate': self.backupDate,
                    'backupIsAutomatic': self.backupIsAutomatic,
                    'backupContent': self.backupContent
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
                    self.backupName = data['backupName']
                    self.backupCategory = data['backupCategory']
                    self.backupOwner = data['backupOwner']
                    self.backupDate = data['backupDate']
                    self.backupIsAutomatic = data['backupIsAutomatic']
                    self.backupContent = data['backupContent']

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
                backupName: {self.backupName}\n\
                backupCategory: {self.backupCategory}\n\
                backupOwner: {self.backupOwner}\n\
                backupDate: {self.backupDate}\n\
                backupIsAutomatic: {self.backupIsAutomatic}\n\
                backupContent: {self.backupContent}\n")
        else:
            return NOT_CONFORM_TEXT
