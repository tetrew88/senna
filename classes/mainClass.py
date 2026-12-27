"""extra import"""
import hashlib
import uuid
import json
import copy
import inspect
import time

from datetime import datetime, timedelta, timezone
from babel.dates import format_date, format_datetime, format_time, get_datetime_format

"""core imports"""
from globalValues import LANGUAGE
from globalValues import BYTES_ENCODING
from globalValues import BASIC_SOURCE_NAME
from globalValues import NOT_CONFORM_TEXT
from globalValues import LEVEL_DEFAULT
from globalValues import LEVEL_LOW
from globalValues import LEVEL_MEDIUM
from globalValues import LEVEL_HIGH
from globalValues import LOCAL_DATETIME_KEYS

"""basic values"""
BASIC_DESCRIPTION = "instance of main class"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all class of the core"

BASIC_TAGS = []#!list of str!
BASIC_EXTRA_DATA = {}#!dict!


class MainClass:
    """
        class contained all basic information/functionality of all class of the core:
            heritage:
                -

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

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes but it is the same on all the computers (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    get_utc_datetime: method used for get a datetime in UTC, a datetime without timezone is in the local time of the computer (return: datetime (None if the value is not usable))
                    get_utc_datetime_from_iso_format: method used for get a datetime in UTC from an iso text, without timezone it is in the local time of the computer (return: datetime)
                    get_local_datetime: method used for get a datetime in the local time of the computer, without timezone (return: datetime (None if the value is not usable))
                    get_displayed_datetime: method used for get the datetime to show to a user: a UTC datetime is converted in the local time of the computer (return: datetime)
                    get_str_datetime: method used for get the text of a datetime, in the language of the core and in the local time of the computer (return: str)
                    remove_local_datetimes: method used for remove from the data of a class the texts of its datetimes in local time, used for the checksum (return: copy of the data)
                    get_attributes_names: method used for get the names of the attributes awaited by the __init__ of the class (return: list(str))
                    get_restored_attributes_names: method used for get the names of the attributes not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict (return: MainClass)
                    __init_from_json__: method used for initialize the class from json value (return: MainClass)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: MainClass)

                check methods:
                    check_id_conformity: method used for check the id attribute conformity (return: bool)
                    check_readOnly_conformity: method used for check the readOnly attribute conformity (return: bool)
                    check_instantiationDatetime_conformity: method used for check the instantiationDatetime attribute conformity (return: bool)
                    check_classId_conformity: method used for check the classId attribute conformity (return: bool)
                    check_classType_conformity: method used for check the classType attribute conformity (return: bool)
                    check_classCode_conformity: method used for check the classCode attribute conformity (return: bool)
                    check_classLevel_conformity: method used for check the classLevel attribute conformity (return: bool)
                    check_className_conformity: method used for check the className attribute conformity (return: bool)
                    check_classDescription_conformity: method used for check the classDescription attribute conformity (return: bool)
                    check_instanceVersion_conformity: method used for check the instanceVersion attribute conformity (return: bool)
                    check_lastModificationDatetime_conformity: method used for check the lastModificationDatetime attribute conformity (return: bool)
                    check_description_conformity: method used for check the description attribute conformity (return: bool)
                    check_extraData_conformity: method used for check the conformity of the extraData attribute (return: bool)
                    check_tags_conformity: method used for check the conformity of the tags attribute (return: bool)
                    check_sourceName_conformity: method used for check the conformity of the sourceName attribute (return: bool)
                    check_timeToLive_conformity: method used for check the conformity of the timeToLive attribute (return: bool)
                    check_checksum_conformity: method used for check the conformity of the checksum attribute (return: bool)
                    check_priority_conformity: method used for check the conformity of the priority attribute (return: bool)
                    check_isActive_conformity: method used for check the isActive attribute conformity (return: bool)
                    check_isConform_conformity: method used for check the isConform attribute conformity (return: bool)
                    check_isExpired_conformity: method used for check the isExpired attribute conformity (return: bool)
                    check_uuid_conformity: method used for check the uuid attribute conformity (return: bool)
                    check_strInstantiationDatetime_conformity: method used for check the strInstantiationDatetime attribute conformity (return: bool)
                    check_strLastModificationDatetime_conformity: method used for check the strLastModificationDatetime attribute conformity (return: bool)
                    check_instantiationDatetimeIsoFormat_conformity: method used for check the instantiationDatetimeIsoFormat attribute conformity (return: bool)
                    check_lastModificationDatetimeIsoFormat_conformity: method used for check the lastModificationDatetimeIsoFormat attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)
                    check_conformity: used for check the conformity of the class, it is the value of isConform (return: bool)

                have methods:
                    have_tag: method used for check if the class have a specific tag (return: bool)

                add methods:
                    add_tag: method used for add a tag in tags (return: bool)

                remove methods:
                    remove_tag: method used for remove a tag of tags (return: bool)

                reset methods:
                    reset_timeToLive: method used for start again the duration of validity of the class (return: bool)

                lock methods:
                    unlock: method used for unlock the class (return: bool)
                    lock: method used for lock the class, it can not be modified until unlock (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)
                    update_lastModificationDatetime: used for update the lastModificationDatetime of the class
                    update_instanceVersion: used for update the instanceVersion of the class
                    update_update_informations: used for update all the update informations

                gestion methods:
                    activate: method used for activate the class (return: bool)
                    disable: method used for disable the class (return: bool)

                restore methods:
                    restore_informations: method used for restore the saved informations of the class, called by __init_from_dict__ (return: bool)
                    restore_identity: method used for restore the uuid and the datetimes of the class from a dict (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)
                    to_json: method used for trans type class in json data (return: str)
                    from_json: method used for set the class from json data (return: bool)
                    to_bytes: method used for trans type class in bytes, used for send the class to another program (return: bytes)
                    from_bytes: method used for set the class from bytes data (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
                    __repr__: text of the class used for the debug (return: str)
                    diff: method used for find the differences with another instance (return: dict ({name of the attribute: {"old": value, "new": value}}))
                    __eq__: ==, allow to know if two instances have the same content (return: bool)
                    __ne__: !=, opposite of == (return: bool)
                    clone: method used for clone the class: same content, new uuid and new datetimes (return: class instance (False if the class is not conform))
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "mainClass", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "mainClass", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            if self.check_attribute_type_conformity(id, int):
                if self.check_attribute_type_conformity(readOnly, bool):
                    if self.check_attribute_type_conformity(classType, str):
                        if self.check_attribute_type_conformity(description, str):
                            if extraData is None or (self.check_attribute_type_conformity(extraData, dict) and all(
                                    self.check_attribute_type_conformity(k, str) for k in extraData.keys())):
                                if self.check_attribute_type_conformity(classId, int):
                                    if self.check_attribute_type_conformity(classLevel, int) and LEVEL_DEFAULT <= classLevel <= LEVEL_HIGH:
                                        if self.check_attribute_type_conformity(classCode, int):
                                            if self.check_attribute_type_conformity(className, str):
                                                if self.check_attribute_type_conformity(isActive, bool):
                                                    if self.check_attribute_type_conformity(instanceVersion, int):
                                                        if self.check_attribute_type_conformity(classDescription, str):
                                                            if tags is None or (self.check_attribute_type_conformity(tags, list) and all(self.check_attribute_type_conformity(tag, str) for tag in tags)):
                                                                if self.check_attribute_type_conformity(sourceName, str):
                                                                    if self.check_attribute_type_conformity(timeToLive, int):
                                                                        if self.check_attribute_type_conformity(priority, int) and LEVEL_DEFAULT <= priority <= LEVEL_HIGH:
                                                                            self._id = id
                                                                            self._readOnly = readOnly
                                                                            self._classType = classType
                                                                            self._description = description

                                                                            # copies: the dict and the list given can be changed later without effect on the class
                                                                            if extraData == None:
                                                                                self._extraData = copy.deepcopy(BASIC_EXTRA_DATA)
                                                                            else:
                                                                                self._extraData = copy.deepcopy(BASIC_EXTRA_DATA | extraData)

                                                                            self._classId = classId
                                                                            self._classCode = classCode
                                                                            self._classLevel = classLevel
                                                                            self._className = className
                                                                            self._isActive = isActive
                                                                            self._instanceVersion = instanceVersion
                                                                            self._classDescription = classDescription

                                                                            if tags == None:
                                                                                self._tags = BASIC_TAGS.copy()
                                                                            else:
                                                                                self._tags = BASIC_TAGS.copy() + tags

                                                                            self._sourceName = sourceName
                                                                            self._timeToLive = timeToLive
                                                                            self._priority = priority

                                                                            # created automatically, restore_identity replaces them when a saved class is loaded
                                                                            self._uuid = str(uuid.uuid4())
                                                                            self._instantiationDatetime = datetime.now(timezone.utc)
                                                                            self._lastModificationDatetime = datetime.now(timezone.utc)
                                                                        else:
                                                                            raise TypeError(
                                                                                "priority must be int between 0 and 3")
                                                                    else:
                                                                        raise TypeError("timeToLive must be int")
                                                                else:
                                                                    raise TypeError("sourceName must be str")
                                                            else:
                                                                raise TypeError("tags must be list of str")
                                                        else:
                                                            raise TypeError("classDescription must be str")
                                                    else:
                                                        raise TypeError("instanceVersion must be int")
                                                else:
                                                    raise TypeError("isActive must be bool")
                                            else:
                                                raise TypeError("className must be str")
                                        else:
                                            raise TypeError("classCode must be int")
                                    else:
                                        raise TypeError("classLevel must be int between 0 and 3")
                                else:
                                    raise TypeError("class id must be int")
                            else:
                                raise TypeError("extraData must be dict with str keys")
                        else:
                            raise TypeError("description must be str")
                    else:
                        raise TypeError("classType must be str")
                else:
                    raise TypeError("readOnly must be bool")
            else:
                raise TypeError("id must be int")

        except Exception as error:
            raise error


    ###static methods###
    @staticmethod
    def check_attribute_type_conformity(attribute, awaitedAttributeType):
        """
            method used for check if an attribute has the awaited type
            (example: check_attribute_type_conformity("text", str) give True, check_attribute_type_conformity(12, str) give False)

                return:
                    bool
        """
        attributeTypeIsConform = False

        if isinstance(attribute, awaitedAttributeType):
            attributeTypeIsConform = True

        return attributeTypeIsConform


    @staticmethod
    def get_utc_datetime(value: datetime):
        """
            method used for get a datetime in UTC, with its timezone, like all the datetime kept by the core
            (a datetime without timezone is in the local time of the computer)

                return:
                    datetime (None if the value is not usable)
        """
        utcDatetime = None

        if MainClass.check_attribute_type_conformity(value, datetime):
            try:
                utcDatetime = value.astimezone(timezone.utc)
            except Exception:
                utcDatetime = None

            # Windows refuses the local dates before 1970: the summer time is ignored for them
            if utcDatetime is None and value.tzinfo is None:
                try:
                    utcDatetime = value.replace(tzinfo=timezone(timedelta(seconds=-time.timezone))).astimezone(timezone.utc)
                except Exception:
                    utcDatetime = None

        return utcDatetime


    @staticmethod
    def get_utc_datetime_from_iso_format(isoFormat: str):
        """
            method used for get a datetime in UTC from an iso text
            (a text without timezone, like in the data saved by the old versions of the core, is in the local time of the computer)

                return:
                    datetime (an exception is raised if the text is not usable: the methods which read data refuse them)
        """
        utcDatetime = MainClass.get_utc_datetime(datetime.fromisoformat(isoFormat))

        if utcDatetime is None:
            raise ValueError("datetime is out of the dates known by python")

        return utcDatetime


    @staticmethod
    def get_local_datetime(value: datetime):
        """
            method used for get a datetime in the local time of the computer, without timezone: used for show a datetime to a user

                return:
                    datetime (None if the value is not usable)
        """
        localDatetime = None

        if MainClass.check_attribute_type_conformity(value, datetime):
            if value.tzinfo is None:
                localDatetime = value
            else:
                utcDatetime = MainClass.get_utc_datetime(value)

                if utcDatetime is not None:
                    try:
                        localDatetime = utcDatetime.astimezone().replace(tzinfo=None)
                    except Exception:
                        localDatetime = None

                    # Windows refuses the local dates before 1970: the summer time is ignored for them
                    if localDatetime is None:
                        try:
                            localDatetime = utcDatetime.astimezone(timezone(timedelta(seconds=-time.timezone))).replace(tzinfo=None)
                        except Exception:
                            localDatetime = None

                    # at the end of the summer time, the same hour exists two times: fold=1 means the second one
                    if localDatetime is not None and MainClass.get_utc_datetime(localDatetime) != utcDatetime:
                        localDatetime = localDatetime.replace(fold=1)

        return localDatetime


    @staticmethod
    def get_displayed_datetime(value: datetime):
        """
            method used for get the datetime to show to a user:
                - a UTC datetime, like all the datetime of the core, is converted in the local time of the computer, without timezone
                - a datetime of another timezone ("Asia/Tokyo") keeps its hour and its timezone

                return:
                    datetime
        """
        displayedDatetime = value

        if value.tzinfo == timezone.utc:
            localDatetime = MainClass.get_local_datetime(value)

            # the first and the last hours known by python do not exist in all the timezones: they stay in UTC
            if localDatetime is not None:
                displayedDatetime = localDatetime

        return displayedDatetime


    @staticmethod
    def get_str_datetime(value: datetime):
        """
            method used for get the text of a datetime, in the language of the core and in the local time of the computer: "26 décembre 2026, 14:30:00"
            (no timezone is written after a local hour, because babel would write that it is a UTC hour)

                return:
                    str
        """
        strDatetime = ""
        displayedDatetime = MainClass.get_displayed_datetime(value)

        if displayedDatetime.tzinfo is None:
            strDate = format_date(displayedDatetime, format='long', locale=LANGUAGE)
            strTime = format_time(displayedDatetime, format='medium', locale=LANGUAGE)

            # babel gives the order of the date and the time in the language: "{1}, {0}" ({1}: date, {0}: time)
            strDatetime = get_datetime_format('long', locale=LANGUAGE).replace("'", "").replace("{0}", strTime).replace("{1}", strDate)
        else:
            strDatetime = format_datetime(displayedDatetime, format='long', locale=LANGUAGE)

        return strDatetime


    @staticmethod
    def remove_local_datetimes(data):
        """
            method used for remove from the data of a class the texts of its datetimes in local time, also in the classes that it contains
            (used for the checksum: it must be the same on all the computers, whatever their timezone, the iso texts in UTC stay in the data)

                return:
                    copy of the data
        """
        cleanedData = data

        if MainClass.check_attribute_type_conformity(data, dict):
            cleanedData = {}

            for key in data.keys():
                # a text is only removed if the same datetime is also in the data in UTC
                if key not in LOCAL_DATETIME_KEYS or LOCAL_DATETIME_KEYS[key] not in data:
                    cleanedData[key] = MainClass.remove_local_datetimes(data[key])

        elif MainClass.check_attribute_type_conformity(data, list):
            cleanedData = [MainClass.remove_local_datetimes(element) for element in data]

        return cleanedData


    @classmethod
    def get_attributes_names(cls):
        """
            method used for get the names of the attributes awaited by the __init__ of the class
            (cls: the class which calls the method, example: File.get_attributes_names() -> cls is File)

            examples:
                __init__(self, event, eventCode) -> ["event", "eventCode"]
                __init__(self, zoneName, **attributes) -> ["zoneName", and all the names awaited by the __init__ of its mother]

                return:
                    list(str)
        """
        attributesNames = []

        # __mro__: the class, then its mother, then the mother of its mother...
        for currentClass in cls.__mro__:
            # a class without its own __init__ uses the one of its mother: the search continues
            if "__init__" in vars(currentClass):
                receiveOthers = False

                # signature: gives the parameters written between the parentheses of the __init__
                for name, parameter in inspect.signature(currentClass.__init__).parameters.items():
                    # VAR_KEYWORD: parameter with two stars (**attributes), it receives all the other attributes
                    if parameter.kind == parameter.VAR_KEYWORD:
                        receiveOthers = True
                    elif name != "self" and name not in attributesNames:
                        attributesNames.append(name)

                # without **attributes, all the names are known: no need to search in the mothers
                if not receiveOthers:
                    break

        return attributesNames


    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (example: File reads the disk when it receives a filePath, a saved file must be loaded without reading the disk)

            the basic classes give all their attributes to the __init__: the list is empty

                return:
                    list(str)
        """
        return []


    @classmethod
    def __init_from_dict__(cls, data: dict):
        """
            method used for init the class from a dict (example: a dict given by to_dict)

            written only one time, here, for all the classes of the core:
                cls is the class which calls the method
                example: File.__init_from_dict__(data) -> cls is File, the method gives a File

            a new class has nothing to write for use it, except if:
                an attribute must not be given to its __init__ -> get_restored_attributes_names
                it has informations to restore after its creation -> restore_informations

                return:
                    instance of the class which calls the method (KeyError if an attribute is missing in the dict)
        """
        self = False

        try:
            if cls.check_attribute_type_conformity(data, dict):
                try:
                    # values given to the __init__: {name of the attribute: value}
                    attributes = {}

                    for name in cls.get_attributes_names():
                        if name not in cls.get_restored_attributes_names():
                            # a dict contains the text of a datetime, the __init__ needs a real datetime
                            # example: eventDatetime is saved in eventDatetimeIsoFormat
                            if f"{name}IsoFormat" in data:
                                attributes[name] = cls.get_utc_datetime_from_iso_format(data[f"{name}IsoFormat"])
                            else:
                                attributes[name] = data[name]

                    # **attributes: each element of the dict is given to the parameter with the same name
                    # same result as MainClass(id=data["id"], description=data["description"], ...)
                    self = cls(**attributes)

                    # informations not given to the __init__ (example: the size of a file)
                    self.restore_informations(data)

                    # it is the same element, not a new one: the uuid and the datetimes come back
                    self.restore_identity(data)
                except Exception as error:
                    raise error
            else:
                raise TypeError("data must be dict")

        except Exception as error:
            raise error

        return self


    @classmethod
    def __init_from_json__(cls, data):
        """
            method used for init the class from a json value (example: a text given by to_json), shared by all the classes

                return:
                    instance of the class which calls the method
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            # the json is only a text of the dict: the same method finishes the work
            self = cls.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self


    @classmethod
    def __init_from_bytes__(cls, data):
        """
            method used for init the class from a bytes value (example: bytes given by to_bytes), shared by all the classes

                return:
                    instance of the class which calls the method
        """
        self = dictData = False

        try:
            if cls.check_attribute_type_conformity(data, bytes):
                self = cls.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self


    ###Properties###
    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._id = value
                self.update_update_informations()
            else:
                raise TypeError("id must be int")
        else:
            raise PermissionError("readOnly class")


    @property
    def readOnly(self):
        return self._readOnly

    @readOnly.setter
    def readOnly(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._readOnly = value
                self.update_update_informations()
            else:
                raise TypeError("readOnly must be bool")
        else:
            raise PermissionError("readOnly class")


    @property
    def instantiationDatetime(self):
        return self._instantiationDatetime

    @instantiationDatetime.setter
    def instantiationDatetime(self, value):
        raise PermissionError('readOnly attribute')


    @property
    def classId(self):
        return self._classId

    @classId.setter
    def classId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._classId = value
                self.update_update_informations()
            else:
                raise TypeError("classId must be int")
        else:
            raise PermissionError("readOnly class")


    @property
    def classType(self):
        return self._classType

    @classType.setter
    def classType(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._classType = value
                self.update_update_informations()
            else:
                raise TypeError("classType must be str")
        else:
            raise PermissionError("readOnly class")


    @property
    def classCode(self):
        return self._classCode

    @classCode.setter
    def classCode(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._classCode = value
                self.update_update_informations()
            else:
                raise TypeError("classCode must be int")
        else:
            raise PermissionError("readOnly class")


    @property
    def classLevel(self):
        return self._classLevel

    @classLevel.setter
    def classLevel(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int) and LEVEL_DEFAULT <= value <= LEVEL_HIGH:
                self._classLevel = value
                self.update_update_informations()
            else:
                raise TypeError("classLevel must be int between 0 and 3")
        else:
            raise PermissionError("readOnly class")


    @property
    def className(self):
        return self._className

    @className.setter
    def className(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._className = value
                self.update_update_informations()
            else:
                raise TypeError("className must be str")
        else:
            raise PermissionError("readOnly class")


    @property
    def classDescription(self):
        return self._classDescription

    @classDescription.setter
    def classDescription(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._classDescription = value
                self.update_update_informations()
            else:
                raise TypeError("classDescription must be str")
        else:
            raise PermissionError("readOnly class")


    @property
    def instanceVersion(self):
        return self._instanceVersion

    @instanceVersion.setter
    def instanceVersion(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._instanceVersion = value
            else:
                raise TypeError("instanceVersion must be int")
        else:
            raise PermissionError("readOnly class")


    @property
    def lastModificationDatetime(self):
        return self._lastModificationDatetime

    @lastModificationDatetime.setter
    def lastModificationDatetime(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, datetime):
                utcDatetime = self.get_utc_datetime(value)

                if utcDatetime is None:
                    raise ValueError("lastModificationDatetime is out of the dates known by python")

                self._lastModificationDatetime = utcDatetime
            else:
                raise TypeError("lastModificationDatetime must be datetime")
        else:
            raise PermissionError("readOnly class")


    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._description = value
                self.update_update_informations()
            else:
                raise TypeError("description must be str")
        else:
            raise PermissionError("readOnly class")


    @property
    def extraData(self):
        # locked class: a copy is given, its modification has no effect on the class
        if self.readOnly:
            return copy.deepcopy(self._extraData)

        return self._extraData

    @extraData.setter
    def extraData(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, dict) and all(
                    self.check_attribute_type_conformity(k, str) for k in value.keys()):
                self._extraData = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("extraData must be dict with str keys")
        else:
            raise PermissionError("readOnly class")


    @property
    def tags(self):
        # locked class: a copy is given, its modification has no effect on the class
        if self.readOnly:
            return copy.deepcopy(self._tags)

        return self._tags

    @tags.setter
    def tags(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, list) and all(
                    self.check_attribute_type_conformity(tag, str) for tag in value):
                self._tags = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("tags must be list of str")
        else:
            raise PermissionError("readOnly class")


    @property
    def sourceName(self):
        return self._sourceName

    @sourceName.setter
    def sourceName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._sourceName = value
                self.update_update_informations()
            else:
                raise TypeError("sourceName must be str")
        else:
            raise PermissionError("readOnly class")


    @property
    def timeToLive(self):
        return self._timeToLive

    @timeToLive.setter
    def timeToLive(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._timeToLive = value
                self.update_update_informations()
            else:
                raise TypeError("timeToLive must be int")
        else:
            raise PermissionError("readOnly class")


    @property
    def priority(self):
        return self._priority

    @priority.setter
    def priority(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int) and LEVEL_DEFAULT <= value <= LEVEL_HIGH:
                self._priority = value
                self.update_update_informations()
            else:
                raise TypeError("priority must be int between 0 and 3")
        else:
            raise PermissionError("readOnly class")


    @property
    def checksum(self):
        # sort_keys: the order of the keys must not change the result
        # the checksum is not in the data: it can not be computed from itself
        data = json.dumps(self.remove_local_datetimes(self.to_dict(excludeChecksum=True)), sort_keys=True).encode(BYTES_ENCODING)

        return hashlib.sha256(data).hexdigest()

    @checksum.setter
    def checksum(self, value):
        raise PermissionError("readOnly attribute")


    @property
    def isActive(self):
        return self._isActive

    @isActive.setter
    def isActive(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._isActive = value
                self.update_update_informations()
            else:
                raise TypeError("isActive must be bool")
        else:
            raise PermissionError("readOnly class")


    @property
    def isConform(self):
        return self.check_conformity()

    @isConform.setter
    def isConform(self, value):
        raise PermissionError("readOnly attribute")


    @property
    def isExpired(self):
        expired = False

        # 0: immortal, the class never expires
        if self.timeToLive > 0:
            if datetime.now(timezone.utc) > (self.lastModificationDatetime + timedelta(seconds=self.timeToLive)):
                expired = True

        return expired

    @isExpired.setter
    def isExpired(self, value):
        raise PermissionError("readOnly attribute")


    @property
    def uuid(self):
        return self._uuid

    @uuid.setter
    def uuid(self, value):
        raise PermissionError("readOnly attribute")


    @property
    def strInstantiationDatetime(self):
        return MainClass.get_str_datetime(self.instantiationDatetime)

    @strInstantiationDatetime.setter
    def strInstantiationDatetime(self, value):
        raise PermissionError("readOnly attribute")


    @property
    def strLastModificationDatetime(self):
        return MainClass.get_str_datetime(self.lastModificationDatetime)

    @strLastModificationDatetime.setter
    def strLastModificationDatetime(self, value):
        raise PermissionError("readOnly attribute")


    @property
    def instantiationDatetimeIsoFormat(self):
        return self.instantiationDatetime.isoformat()

    @instantiationDatetimeIsoFormat.setter
    def instantiationDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")


    @property
    def lastModificationDatetimeIsoFormat(self):
        return self.lastModificationDatetime.isoformat()

    @lastModificationDatetimeIsoFormat.setter
    def lastModificationDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")


    ###methods###
    """check methods"""
    def check_id_conformity(self):
        """
            method used for check the conformity of the id attribute

                return:
                    bool
        """
        idIsConform = False

        if self.check_attribute_type_conformity(self.id, int):
            idIsConform = True

        return idIsConform


    def check_readOnly_conformity(self):
        """
            method used for check the conformity of the readOnly attribute

                return:
                    bool
        """
        readOnlyIsConform = False

        if self.check_attribute_type_conformity(self.readOnly, bool):
            readOnlyIsConform = True

        return readOnlyIsConform


    def check_instantiationDatetime_conformity(self):
        """
            method used for check the conformity of the instantiationDatetime attribute

                return:
                    bool
        """
        instantiationDatetimeIsConform = False

        if self.check_attribute_type_conformity(self.instantiationDatetime, datetime):
            instantiationDatetimeIsConform = True

        return instantiationDatetimeIsConform


    def check_classId_conformity(self):
        """
            method used for check the conformity of the classId attribute

                return:
                    bool
        """
        classIdIsConform = False

        if self.check_attribute_type_conformity(self.classId, int):
            classIdIsConform = True

        return classIdIsConform


    def check_classType_conformity(self):
        """
            method used for check the conformity of the classType attribute

                return:
                    bool
        """
        classTypeIsConform = False

        if self.check_attribute_type_conformity(self.classType, str):
            classTypeIsConform = True

        return classTypeIsConform


    def check_classCode_conformity(self):
        """
            method used for check the conformity of the classCode attribute

                return:
                    bool
        """
        classCodeIsConform = False

        if self.check_attribute_type_conformity(self.classCode, int):
            classCodeIsConform = True

        return classCodeIsConform


    def check_classLevel_conformity(self):
        """
            method used for check the conformity of the classLevel attribute

                return:
                    bool
        """
        classLevelIsConform = False

        if self.check_attribute_type_conformity(self.classLevel, int):
            if LEVEL_DEFAULT <= self.classLevel <= LEVEL_HIGH:
                classLevelIsConform = True

        return classLevelIsConform


    def check_className_conformity(self):
        """
            method used for check the conformity of the className attribute

                return:
                    bool
        """
        classNameIsConform = False

        if self.check_attribute_type_conformity(self.className, str):
            classNameIsConform = True

        return classNameIsConform


    def check_classDescription_conformity(self):
        """
            method used for check the conformity of the classDescription attribute

                return:
                    bool
        """
        classDescriptionIsConform = False

        if self.check_attribute_type_conformity(self.classDescription, str):
            classDescriptionIsConform = True

        return classDescriptionIsConform


    def check_instanceVersion_conformity(self):
        """
            method used for check the conformity of the instanceVersion attribute

                return:
                    bool
        """
        instanceVersionIsConform = False

        if self.check_attribute_type_conformity(self.instanceVersion, int):
            instanceVersionIsConform = True

        return instanceVersionIsConform


    def check_lastModificationDatetime_conformity(self):
        """
            method used for check the conformity of the lastModificationDatetime attribute

                return:
                    bool
        """
        lastModificationDatetimeIsConform = False

        if self.check_attribute_type_conformity(self.lastModificationDatetime, datetime):
            lastModificationDatetimeIsConform = True

        return lastModificationDatetimeIsConform


    def check_description_conformity(self):
        """
            method used for check the conformity of the description attribute

                return:
                    bool
        """
        descriptionIsConform = False

        if self.check_attribute_type_conformity(self.description, str):
            descriptionIsConform = True

        return descriptionIsConform


    def check_extraData_conformity(self):
        """
            method used for check the conformity of the extraData attribute

                return:
                    bool
        """
        extraDataIsConform = False

        if self.check_attribute_type_conformity(self.extraData, dict):
            if all(self.check_attribute_type_conformity(key, str) for key in self.extraData.keys()):
                extraDataIsConform = True

        return extraDataIsConform


    def check_tags_conformity(self):
        """
            method used for check the conformity of the tags attribute

                return:
                    bool
        """
        tagsIsConform = False

        if self.check_attribute_type_conformity(self.tags, list):
            if all(self.check_attribute_type_conformity(tag, str) for tag in self.tags):
                tagsIsConform = True

        return tagsIsConform


    def check_sourceName_conformity(self):
        """
            method used for check the conformity of the sourceName attribute

                return:
                    bool
        """
        sourceNameIsConform = False

        if self.check_attribute_type_conformity(self.sourceName, str):
            sourceNameIsConform = True

        return sourceNameIsConform


    def check_timeToLive_conformity(self):
        """
            method used for check the conformity of the timeToLive attribute

                return:
                    bool
        """
        timeToLiveIsConform = False

        if self.check_attribute_type_conformity(self.timeToLive, int):
            timeToLiveIsConform = True

        return timeToLiveIsConform


    def check_priority_conformity(self):
        """
            method used for check the conformity of the priority attribute

                return:
                    bool
        """
        priorityIsConform = False

        if self.check_attribute_type_conformity(self.priority, int):
            if LEVEL_DEFAULT <= self.priority <= LEVEL_HIGH:
                priorityIsConform = True

        return priorityIsConform


    def check_checksum_conformity(self):
        """
            method used for check the conformity of the checksum attribute

                return:
                    bool
        """
        checksumIsConform = False

        if self.check_attribute_type_conformity(self.checksum, str):
            checksumIsConform = True

        return checksumIsConform


    def check_isActive_conformity(self):
        """
            method used for check the conformity of the isActive attribute

                return:
                    bool
        """
        isActiveIsConform = False

        if self.check_attribute_type_conformity(self.isActive, bool):
            isActiveIsConform = True

        return isActiveIsConform


    def check_isConform_conformity(self):
        """
            method used for check the conformity of the isConform attribute

                return:
                    bool
        """
        isConformIsConform = False

        if self.check_attribute_type_conformity(self.isConform, bool):
            isConformIsConform = True

        return isConformIsConform


    def check_isExpired_conformity(self):
        """
            method used for check the conformity of the isExpired attribute

                return:
                    bool
        """
        isExpiredIsConform = False

        if self.check_attribute_type_conformity(self.isExpired, bool):
            isExpiredIsConform = True

        return isExpiredIsConform


    def check_uuid_conformity(self):
        """
            method used for check the conformity of the uuid attribute

                return:
                    bool
        """
        uuidIsConform = False

        if self.check_attribute_type_conformity(self.uuid, str):
            uuidIsConform = True

        return uuidIsConform


    def check_strInstantiationDatetime_conformity(self):
        """
            method used for check the conformity of the strInstantiationDatetime attribute

                return:
                    bool
        """
        strInstantiationDatetimeIsConform = False

        if self.check_attribute_type_conformity(self.strInstantiationDatetime, str):
            strInstantiationDatetimeIsConform = True

        return strInstantiationDatetimeIsConform


    def check_strLastModificationDatetime_conformity(self):
        """
            method used for check the conformity of the strLastModificationDatetime attribute

                return:
                    bool
        """
        strLastModificationDatetimeIsConform = False

        if self.check_attribute_type_conformity(self.strLastModificationDatetime, str):
            strLastModificationDatetimeIsConform = True

        return strLastModificationDatetimeIsConform


    def check_instantiationDatetimeIsoFormat_conformity(self):
        """
            method used for check the conformity of the instantiationDatetimeIsoFormat attribute

                return:
                    bool
        """
        instantiationDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.instantiationDatetimeIsoFormat, str):
            instantiationDatetimeIsoFormatIsConform = True

        return instantiationDatetimeIsoFormatIsConform


    def check_lastModificationDatetimeIsoFormat_conformity(self):
        """
            method used for check the conformity of the lastModificationDatetimeIsoFormat attribute

                return:
                    bool
        """
        lastModificationDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.lastModificationDatetimeIsoFormat, str):
            lastModificationDatetimeIsoFormatIsConform = True

        return lastModificationDatetimeIsoFormatIsConform


    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if (
                self.check_id_conformity() and self.check_readOnly_conformity() and self.check_instantiationDatetime_conformity()
                and self.check_classId_conformity() and self.check_classType_conformity() and self.check_classCode_conformity()
                and self.check_classLevel_conformity() and self.check_className_conformity() and self.check_classDescription_conformity()
                and self.check_instanceVersion_conformity() and self.check_lastModificationDatetime_conformity()
                and self.check_description_conformity() and self.check_extraData_conformity()
                and self.check_isActive_conformity() and self.check_uuid_conformity()
                and self.check_strInstantiationDatetime_conformity() and self.check_instantiationDatetimeIsoFormat_conformity()
                and self.check_strLastModificationDatetime_conformity()
                and self.check_lastModificationDatetimeIsoFormat_conformity()
                and self.check_tags_conformity() and self.check_sourceName_conformity()
                and self.check_timeToLive_conformity() and self.check_priority_conformity()):
            attributesAreConform = True

        return attributesAreConform


    def check_conformity(self):
        """
            method used for check the conformity of the class

                return:
                    bool
        """
        classIsConform = False

        if self.check_attributes_conformity():
            classIsConform = True

        return classIsConform


    """have methods"""
    def have_tag(self, tag: str):
        """
            method used for check if the class have a specific tag

                return:
                    bool
        """
        haveTag = False

        if self.check_attribute_type_conformity(tag, str) and self.check_tags_conformity():
            if tag in self.tags:
                haveTag = True

        return haveTag


    """add methods"""
    def add_tag(self, tag: str):
        """
            method used for add a tag to the class tags

                return:
                    bool
        """
        tagAdded = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(tag, str) and self.check_tags_conformity():
                # the same tag is never added two times
                if self.have_tag(tag) == False:
                    self.tags.append(tag)
                    self.update_update_informations()
                    tagAdded = True

        return tagAdded


    """remove methods"""
    def remove_tag(self, tag: str):
        """
            method used for remove a tag from the class tags

                return:
                    bool
        """
        tagRemoved = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(tag, str) and self.check_tags_conformity():
                if self.have_tag(tag) == True:
                    self.tags.remove(tag)
                    self.update_update_informations()
                    tagRemoved = True

        return tagRemoved


    """reset methods"""
    def reset_timeToLive(self):
        """
            method used for start again the duration of validity of the class
            (the timeToLive is counted since the last modification: only this datetime changes)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            self.update_lastModificationDatetime()
            success = True

        return success


    """lock methods"""
    def lock(self):
        """
            method used for lock the class, it can not be modified until unlock

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            self.readOnly = True
            success = True

        return success


    def unlock(self):
        """
            method used for unlock the class, it can be modified again

                return:
                    bool
        """
        success = False

        if self.readOnly:
            # _readOnly: the readOnly property refuses all the modifications of a locked class
            self._readOnly = False
            self.update_update_informations()
            success = True

        return success


    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (a bad value raise an error, the keys read before it are already updated)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "id":
                        self.id = updateData[key]
                        success = True

                    elif key == "classId":
                        self.classId = updateData[key]
                        success = True

                    elif key == "classType":
                        self.classType = updateData[key]
                        success = True

                    elif key == "classCode":
                        self.classCode = updateData[key]
                        success = True

                    elif key == "classLevel":
                        self.classLevel = updateData[key]
                        success = True

                    elif key == "className":
                        self.className = updateData[key]
                        success = True

                    elif key == "classDescription":
                        self.classDescription = updateData[key]
                        success = True

                    elif key == "description":
                        self.description = updateData[key]
                        success = True

                    elif key == "extraData":
                        self.extraData = updateData[key]
                        success = True

                    elif key == "isActive":
                        self.isActive = updateData[key]
                        success = True

                    elif key == "tags":
                        self.tags = updateData[key]
                        success = True

                    elif key == "sourceName":
                        self.sourceName = updateData[key]
                        success = True

                    elif key == "timeToLive":
                        self.timeToLive = updateData[key]
                        success = True

                    elif key == "priority":
                        self.priority = updateData[key]
                        success = True

                    else:
                        pass

                # after the other keys: each modification increases the instanceVersion, the value given must be the last
                if "instanceVersion" in updateData.keys():
                    self.instanceVersion = updateData["instanceVersion"]
                    success = True

                if "lastModificationDatetime" in updateData.keys():
                    self.lastModificationDatetime = updateData["lastModificationDatetime"]
                    success = True

                # always the last: after readOnly, nothing can be modified
                if "readOnly" in updateData.keys():
                    self.readOnly = updateData["readOnly"]

                    # the modification of readOnly has increased the instanceVersion: the value given comes back
                    if "instanceVersion" in updateData.keys():
                        self._instanceVersion = self.instanceVersion - 1

                    success = True

        return success


    def update_lastModificationDatetime(self):
        """
            method used for update the lastModificationDatetime of the class: now, in UTC
        """
        self._lastModificationDatetime = datetime.now(timezone.utc)


    def update_instanceVersion(self):
        """
            method used for increase the instanceVersion of the class by 1
        """
        self._instanceVersion = self._instanceVersion + 1


    def update_update_informations(self):
        """
            method used for update all update informations, called at each modification of the class
        """
        self.update_lastModificationDatetime()
        self.update_instanceVersion()


    """gestion methods"""
    def activate(self):
        """
            method used for activate the class

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            self.isActive = True
            success = True

        return success


    def disable(self):
        """
            method used for disable the class

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            self.isActive = False
            success = True

        return success


    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type class to dict
            (excludeChecksum: True for a dict without the checksum)

                return:
                    dict ({} if the class is not conform)
        """
        data = {}

        if self.check_conformity():
            data = {
                'id': self.id,
                'readOnly': self.readOnly,
                'classId': self.classId,
                'classType': self.classType,
                'classCode': self.classCode,
                'classLevel': self.classLevel,
                'className': self.className,
                'classDescription': self.classDescription,
                'description': self.description,
                'extraData': self.extraData,
                'tags': self.tags,
                'sourceName': self.sourceName,
                'timeToLive': self.timeToLive,
                'priority': self.priority,
                'isActive': self.isActive,
                'isConform': self.isConform,
                'uuid': self.uuid,
                'strInstantiationDatetime': self.strInstantiationDatetime,
                'strLastModificationDatetime': self.strLastModificationDatetime,
                'instantiationDatetimeIsoFormat': self.instantiationDatetimeIsoFormat,
                'lastModificationDatetimeIsoFormat': self.lastModificationDatetimeIsoFormat,
                'instanceVersion': self.instanceVersion
            }

            if excludeChecksum == False:
                data["checksum"] = self.checksum

        return data


    def restore_informations(self, data: dict):
        """
            method used for restore the saved informations of the class, called by __init_from_dict__ after the creation of the class
            (nothing to restore for the basic classes: the __init__ has received all the attributes)

            a class which searches its informations (on the disk, on the computer...) writes its own restore_informations

                return:
                    bool
        """
        return True


    def restore_identity(self, data: dict):
        """
            method used for restore the uuid and the datetimes of the class from a dict
            (a saved class which is loaded must be the same class, not a new one)

                return:
                    bool (True if the uuid is restored)
        """
        success = False

        if "uuid" in data:
            if self.check_attribute_type_conformity(data["uuid"], str):
                self._uuid = data["uuid"]
                success = True
            else:
                raise TypeError("uuid must be str")

        if "instantiationDatetimeIsoFormat" in data:
            self._instantiationDatetime = self.get_utc_datetime_from_iso_format(data["instantiationDatetimeIsoFormat"])

        if "lastModificationDatetimeIsoFormat" in data:
            self._lastModificationDatetime = self.get_utc_datetime_from_iso_format(data["lastModificationDatetimeIsoFormat"])

        return success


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
                    self.id = data['id']
                    self.classId = data['classId']
                    self.classType = data['classType']
                    self.classCode = data['classCode']
                    self.classLevel = data['classLevel']
                    self.className = data['className']
                    self.classDescription = data['classDescription']
                    self.description = data['description']
                    self.extraData = data['extraData']
                    self.isActive = data['isActive']
                    self.tags = data['tags']
                    self.sourceName = data['sourceName']
                    self.timeToLive = data['timeToLive']
                    self.priority = data['priority']

                    # after the other attributes: a locked class can not be modified
                    self.readOnly = data["readOnly"]

                    if self.check_attribute_type_conformity(data['uuid'], str) == False:
                        raise TypeError("uuid must be str")

                    if self.check_attribute_type_conformity(data['instanceVersion'], int) == False:
                        raise TypeError("instanceVersion must be int")

                    # _uuid, _instanceVersion...: their properties can not be used, they are readonly or they change the update informations
                    self._uuid = data['uuid']
                    self._instantiationDatetime = self.get_utc_datetime_from_iso_format(data['instantiationDatetimeIsoFormat'])
                    self._instanceVersion = data['instanceVersion']
                    self._lastModificationDatetime = self.get_utc_datetime_from_iso_format(data['lastModificationDatetimeIsoFormat'])

                    success = True

                except Exception as error:
                    success = False


                if not success:
                    self.__dict__.update(backup)

        return success


    def to_json(self):
        """
            method used for trans type class in json data

                return:
                    json data (str) ("{}" if the class is not conform)
        """
        classData = jsonData = False

        jsonData = json.dumps({})

        if self.check_conformity():
            classData = self.to_dict()

            if self.check_attribute_type_conformity(classData, dict):
                jsonData = json.dumps(classData)

        return jsonData


    def from_json(self, jsonData):
        """
            method used for set the class from json data

                return:
                    bool
        """
        success = data = False

        if self.readOnly == False:
            try:
                data = json.loads(jsonData)

                if self.check_attribute_type_conformity(data, dict):
                    if self.from_dict(data):
                        success = True

            except Exception as error:
                success = False

        return success


    def to_bytes(self):
        """
            method used for trans type class in bytes, used for send the class to another program

                return:
                    bytes data (b"{}" if the class is not conform)
        """
        bytesData = jsonData = False

        bytesData = json.dumps({}).encode(BYTES_ENCODING)

        if self.check_conformity():
            try:
                jsonData = self.to_json()

                bytesData = jsonData.encode(BYTES_ENCODING)

            except Exception as error:
                bytesData = json.dumps({}).encode(BYTES_ENCODING)

        return bytesData


    def from_bytes(self, bytesData: bytes):
        """
            method used for set the class from bytes data

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(bytesData, bytes):
                try:
                    if self.from_json(bytesData.decode(BYTES_ENCODING)):
                        success = True
                except Exception as error:
                    success = False

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"\n\
                id: {self.id}\n\
                readOnly: {self.readOnly}\n\
                classCode: {self.classCode}\n\
                classLevel: {self.classLevel}\n\
                className: {self.className}\n\
                classId: {self.classId}\n\
                classType: {self.classType}\n\
                classDescription: {self.classDescription}\n\
                instanceVersion: {self.instanceVersion}\n\
                description: {self.description}\n\
                extraData: {self.extraData}\n\
                tags: {self.tags}\n\
                sourceName: {self.sourceName}\n\
                timeToLive: {self.timeToLive}\n\
                priority: {self.priority}\n\
                checksum: {self.checksum}\n\
                isActive: {self.isActive}\n\
                isConform: {self.isConform}\n\
                isExpired: {self.isExpired}\n\
                strInstantiationDatetime: {self.strInstantiationDatetime}\n\
                strLastModificationDatetime: {self.strLastModificationDatetime}\n\
                instantiationDatetimeIsoFormat: {self.instantiationDatetimeIsoFormat}\n\
                lastModificationDatetimeIsoFormat: {self.lastModificationDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT


    def __repr__(self):
        """
            method used for get the text of the class for the debug

                return:
                    str
        """
        return f"\n######{self.className} debug######{self.__str__()}###########################\n"


    def __eq__(self, other):
        """
            method used by ==: two instances are equal if they are conform and if they have the same content

                return:
                    bool
        """
        isEqual = False

        if isinstance(other, self.__class__):
            if self.check_conformity() and other.check_conformity():
                if self.to_dict(excludeChecksum=True) == other.to_dict(excludeChecksum=True):
                    isEqual = True

        return isEqual


    def __ne__(self, other):
        """
            method used by !=, opposite of ==

                return:
                    bool
        """
        return not self.__eq__(other)


    def diff(self, other):
        """
            method used for compare two instances of the same class and get the differences

                return:
                    dict ({name of the attribute: {"old": value of this instance, "new": value of the other instance}}, {} without difference)
        """
        differences = {}

        if isinstance(other, self.__class__):
            if self.check_conformity() and other.check_conformity():
                selfDict = self.to_dict()
                otherDict = other.to_dict()

                for key in selfDict.keys():
                    if key in otherDict.keys():
                        if selfDict[key] != otherDict[key]:
                            differences[key] = {
                                "old": selfDict[key],
                                "new": otherDict[key]
                            }

        return differences


    def clone(self, readOnly: bool = None):
        """
            method used for clone the class: same content, new uuid and new datetimes

                return:
                    class instance (False if the class is not conform)
        """
        clone = False

        if self.check_conformity():
            data = copy.deepcopy(self.to_dict(excludeChecksum=True))

            if readOnly is not None:
                if self.check_attribute_type_conformity(readOnly, bool):
                    data["readOnly"] = readOnly
                else:
                    raise TypeError("readOnly must be bool")

            # without them, the clone receives a new uuid and new datetimes: it is another instance
            del data["uuid"]
            del data["instantiationDatetimeIsoFormat"]
            del data["lastModificationDatetimeIsoFormat"]

            clone = self.__init_from_dict__(data)

        return clone