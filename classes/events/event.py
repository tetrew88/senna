"""extra import"""
import inspect
import json
from datetime import datetime, timezone

"""core imports"""
from classes.mainClass import *
from globalValues import LANGUAGE
from globalValues import BYTES_ENCODING

"""basic values"""
BASIC_DESCRIPTION = "instance of event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all event of the core"

class Event(MainClass, Exception):
    """
        class contained all basic information/functinality of all event of the core:
            heritage:
                MainClass
                Exception

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int
                priority: int

                eventId: int
                eventType: str
                event: str
                subEvent: str
                eventDatetime: datetime
                eventCode: int
                eventLevel: int (0: default, 1: low, 2: medium, 3: high)
                processed: bool

            properties:
                readOnly: allow to know is the class was lock (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: uuid of the element (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: time validity of the element (int(0: immortal))
                    instantiationDatetime: datetime creation of the class (datetime) (readonly)
                    strInstantiationDatetime (str) (readonly)
                    instantiationDatetimeIsoFormat (str) (readonly)

                    update informations:
                        instanceVersion: instanceVersion of the class (int)
                        lastModificationDatetime: datetime of the last modification of the class (datetime)
                        strLastModificationDatetime (str) (readonly)
                        lastModificationDatetimeIsoFormat (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                event informations:
                    eventId: id of the event (int)
                    eventType: type of the event (str)
                    event: event (str)
                    subEvent: sub event (str)
                    eventDatetime: datetime of the event, in UTC (datetime) (readonly)
                    strEventDatetime: text in the local time of the computer (str) (readonly)
                    eventDatetimeIsoFormat (str) (readonly)
                    eventCode: code of the event (int)
                    eventLevel: level of the event (int) (0: default: 1: low, 2: medium, 3: high)
                    processed: allow to know if the event was processed (bool)

                extra:
                    description: description element (str)
                    extraData: used for stock extra data of the element(dict)
                    tags: list of tag (list(str))
                    checksum: checksum of the class (str)
                    priority: priority of the element (int (0: default 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform (bool) (readOnly)
                    isExpired: allow to know if the class is expired (bool) (readOnly)
                    
            methods:
                __init__: init of the class

                static methods:
                    check_attribute_type_conformity: method used for check the conformity of an attribute (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict (return: Event)
                    __init_from_json__: method used for initialize the class from json value (return: Event)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: Event)

                check methods:
                    check_id_conformity: method used for check the id attribute conformity (return: bool)
                    check_readOnly_conformity: method used for check the readOnly attribute conformity (return: bool)
                    check_instantiationDatetime_conformity: method used for check the instantiationDatetime attribute conformity (return: bool)
                    check_classId_conformity: method used for check the classId attribute conformity (return: bool)
                    check_classType_conformity: method used for check the classType attribute conformity (return: bool)
                    check_classCode_conformity: method used for check the class code attribute conformity (return: bool)
                    check_classLevel_conformity: method used for check the classLevel attribute conformity (return: bool)
                    check_className_conformity: method used for check the className attribute conformity (return: bool)
                    check_classDescription_conformity: method used for check the description attribute conformity (return: bool)
                    check_instanceVersion_conformity: method used for check the instanceVersion attribute conformity (return: bool)
                    check_lastModificationDatetime_conformity: method used for check the lastModificationDatetime attribute conformity (return: bool)
                    check_description_conformity: method used for check the description attribute conformity (return: bool)
                    check_extraData_conformity: method used for check the conformity of the extraData attribute (return: bool)
                    check_tags_conformity: method used for check the conformity of the tags attribute (return: bool)
                    check_sourceName_conformity: method used for check the conformity of the sourceName attribute (return: bool)
                    check_timeToLive_conformity: method used for check the conformity of the timeToLive attribute (return: bool)
                    check_checksum_conformity: method used for check the conformity of the checksum conformity (return: bool)
                    check_priority_conformity: method used for check the conformity of the priority attribute (return: bool)
                    check_isActive_conformity: method used for check the isActive attribute conformity (return: bool)
                    check_isConform_conformity: method used for check the isConform attribute conformity (return: bool)
                    check_isExpired_conformity: method used for check the isExpired attribute conformity (return: bool)
                    check_uuid_conformity: method used for check the uuid attribute conformity (return: bool)
                    check_strInstantiationDatetime_conformity: method used for check the strInstantiationDatetime attribute conformity (return: bool)
                    check_strLastModificationDatetime_conformity: method used for check the strLastModificationDatetime attribute conformity (return: bool)
                    check_instantiationDatetimeIsoFormat_conformity: method used for check the instantiationDatetimeIsoFormat attribute conformity (return: bool)
                    check_lastModificationDatetimeIsoFormat_conformity: method used for check the lastModificationDatetimeIsoFormat attribute conformity (return: bool)
                    check_eventId_conformity: method used for check the eventId attribute conformity (return: bool)
                    check_eventType_conformity: method used for check the eventType attribute conformity (return: bool)
                    check_event_conformity: method used for check the conformity of the event (return: bool)
                    check_subEvent_conformity: method used for check the subEvent attribute conformity (return: bool)
                    check_eventDatetime_conformity: method used for check the eventDatetime attribute conformity (return: bool)
                    check_eventCode_conformity: method used for check the eventCode attribute conformity (return: bool)
                    check_eventLevel_conformity: method used for check the eventLevel attribute conformity (return: bool)
                    check_processed_conformity: method used for check the processed attribute conformity (return: bool)
                    check_strEventDatetime_conformity: method used for check the strEventDatetime attribute conformity (return: bool)
                    check_eventDatetimeIsoFormat_conformity: method used for check the eventDatetimeIsoFormat attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)
                    check_conformity: used for check the conformity of the class (return: bool)

                have methods:
                    have_tag: method used for check if the class have a specific tag (return: bool)

                add methods:
                    add_tag: method used for add a tag in tags (return: bool)

                remove methods:
                    remove_tag: method used for remove a tag in tags (return: bool)

                reset methods:
                    reset_timeToLive: method used for reset the timeToLive (return: bool)

                lock methods:
                    unlock: method used for unlock the class (return: bool)
                    lock: method used for lock the class (return: bool)

                update methods:
                    update: used for update the class (return: bool)
                    update_lastModificationDatetime: used for update the lastModificationDatetime of the class
                    update_instanceVersion: used for update the instanceVersion of the class
                    update_update_informations: used for update all the update informations

                gestion methods:
                    activate: method used for active the class (return: bool)
                    disable: method used for disable the class (return: bool)
                    treat: method used for set the processed attribute on true (return: bool)
                    untreat: method used for set the processed attribute on false (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)
                    to_json: method used for trans type class in json data (return: json data)
                    from_json: method used for set the class from json data (return: bool)
                    to_bytes: method used for trans type class in bytes (return: bytes data)
                    from_bytes: method used for set the class from bytes data (return: bool)

                base methods:
                    __str__
                    __repr__
                    diff
                    __eq__
                    __ne__
                    clone: method used for clone the class (return: class instance)
    """

    def __init__(self, eventId: int = 0, eventType: str = "event", event: str = "event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "Event", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Event", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(eventId, int):
                if self.check_attribute_type_conformity(eventType, str):
                    if self.check_attribute_type_conformity(event, str):
                        if self.check_attribute_type_conformity(subEvent, str):
                            if eventDatetime is None or self.check_attribute_type_conformity(eventDatetime, datetime):
                                if self.check_attribute_type_conformity(eventCode, int):
                                    if self.check_attribute_type_conformity(eventLevel, int) and LEVEL_DEFAULT <= eventLevel <= LEVEL_HIGH:
                                        if self.check_attribute_type_conformity(processed, bool):
                                            self._eventId = eventId
                                            self._eventType = eventType
                                            self._event = event
                                            self._subEvent = subEvent

                                            if eventDatetime is None:
                                                self._eventDatetime = datetime.now(timezone.utc)
                                            else:
                                                self._eventDatetime = self.get_utc_datetime(eventDatetime)

                                                if self._eventDatetime is None:
                                                    raise ValueError("eventDatetime is out of the dates known by python")

                                            self._eventCode = eventCode
                                            self._eventLevel = eventLevel
                                            self._processed = processed

                                            Exception.__init__(self, self.event)
                                        else:
                                            raise TypeError("processed must be bool")
                                    else:
                                        raise TypeError("eventLevel must be int between 0 and 3")
                                else:
                                    raise TypeError("eventCode must be int")
                            else:
                                raise TypeError("eventDatetime must be datetime")
                        else:
                            raise TypeError("subEvent must be str")
                    else:
                        raise TypeError("event must be str")
                else:
                    raise TypeError("eventType must be str")
            else:
                raise TypeError("eventId must be int")

        except Exception as error:
            raise error


    ###static methods###
    @classmethod
    def get_attributes_names(cls):
        """
            method used for get the names of the attributes that the __init__ of the class need
            (if the __init__ have a **parameter, the attributes of its mother are added)

                return:
                    list
        """
        attributesNames = []

        for currentClass in cls.__mro__:
            if "__init__" in vars(currentClass):
                receiveOthers = False

                for name, parameter in inspect.signature(currentClass.__init__).parameters.items():
                    if parameter.kind == parameter.VAR_KEYWORD:
                        receiveOthers = True
                    elif name != "self" and name not in attributesNames:
                        attributesNames.append(name)

                if not receiveOthers:
                    break

        return attributesNames

    @classmethod
    def __init_from_dict__(cls, data: dict):
        """
            method used for init the class from a dict, shared by all the events and errors: cls is the class which call the method

                return:
                    instance of the class which call the method
        """
        self = False

        try:
            if cls.check_attribute_type_conformity(data, dict):
                try:
                    attributes = {}

                    for name in cls.get_attributes_names():
                        if name == "eventDatetime":
                            attributes[name] = cls.get_utc_datetime_from_iso_format(data["eventDatetimeIsoFormat"])
                        else:
                            attributes[name] = data[name]

                    self = cls(**attributes)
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
            method used for init the class from a json value, shared by all the events and errors

                return:
                    instance of the class which call the method
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = cls.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @classmethod
    def __init_from_bytes__(cls, data):
        """
            method used for init the class from a bytes value, shared by all the events and errors

                return:
                    instance of the class which call the method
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
    def eventId(self):
        return self._eventId

    @eventId.setter
    def eventId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._eventId = value
                self.update_update_informations()
            else:
                raise TypeError("eventId must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def eventType(self):
        return self._eventType

    @eventType.setter
    def eventType(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._eventType = value
                self.update_update_informations()
            else:
                raise TypeError("eventType must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def event(self):
        return self._event

    @event.setter
    def event(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._event = value
                Exception.__init__(self, self.event)
                self.update_update_informations()
            else:
                raise TypeError("event must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def subEvent(self):
        return self._subEvent

    @subEvent.setter
    def subEvent(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._subEvent = value
                self.update_update_informations()
            else:
                raise TypeError("subEvent must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def eventDatetime(self):
        return self._eventDatetime

    @eventDatetime.setter
    def eventDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def eventCode(self):
        return self._eventCode

    @eventCode.setter
    def eventCode(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._eventCode = value
                self.update_update_informations()
            else:
                raise TypeError("eventCode must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def eventLevel(self):
        return self._eventLevel

    @eventLevel.setter
    def eventLevel(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int) and LEVEL_DEFAULT <= value <= LEVEL_HIGH:
                self._eventLevel = value
                self.update_update_informations()
            else:
                raise TypeError("eventLevel must be int between 0 and 3")
        else:
            raise PermissionError("readOnly class")

    @property
    def processed(self):
        return self._processed

    @processed.setter
    def processed(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._processed = value
                self.update_update_informations()
            else:
                raise TypeError("processed must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def strEventDatetime(self):
        return MainClass.get_str_datetime(self.eventDatetime)

    @strEventDatetime.setter
    def strEventDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def eventDatetimeIsoFormat(self):
        return self.eventDatetime.isoformat()

    @eventDatetimeIsoFormat.setter
    def eventDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")


    ###methods###
    """check methods"""
    def check_eventId_conformity(self):
        eventIdIsConform = False

        if self.check_attribute_type_conformity(self.eventId, int):
            eventIdIsConform = True

        return eventIdIsConform

    def check_eventType_conformity(self):
        eventTypeIsConform = False

        if self.check_attribute_type_conformity(self.eventType, str):
            eventTypeIsConform = True

        return eventTypeIsConform

    def check_event_conformity(self):
        eventIsConform = False

        if self.check_attribute_type_conformity(self.event, str):
            eventIsConform = True

        return eventIsConform

    def check_subEvent_conformity(self):
        subEventIsConform = False

        if self.check_attribute_type_conformity(self.subEvent, str):
            subEventIsConform = True

        return subEventIsConform

    def check_eventDatetime_conformity(self):
        eventDatetimeIsConform = False

        if self.check_attribute_type_conformity(self.eventDatetime, datetime):
            eventDatetimeIsConform = True

        return eventDatetimeIsConform

    def check_eventCode_conformity(self):
        eventCodeIsConform = False

        if self.check_attribute_type_conformity(self.eventCode, int):
            eventCodeIsConform = True

        return eventCodeIsConform

    def check_eventLevel_conformity(self):
        eventLevelIsConform = False

        if self.check_attribute_type_conformity(self.eventLevel, int):
            if LEVEL_DEFAULT <= self.eventLevel <= LEVEL_HIGH:
                eventLevelIsConform = True

        return eventLevelIsConform

    def check_processed_conformity(self):
        processedIsConform = False

        if self.check_attribute_type_conformity(self.processed, bool):
            processedIsConform = True

        return processedIsConform

    def check_strEventDatetime_conformity(self):
        strEventDatetimeIsConform = False

        if self.check_attribute_type_conformity(self.strEventDatetime, str):
            strEventDatetimeIsConform = True

        return strEventDatetimeIsConform

    def check_eventDatetimeIsoFormat_conformity(self):
        eventDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.eventDatetimeIsoFormat, str):
            eventDatetimeIsoFormatIsConform = True

        return eventDatetimeIsoFormatIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_eventId_conformity() and self.check_eventType_conformity() and self.check_event_conformity()
                    and self.check_subEvent_conformity() and self.check_eventDatetime_conformity()
                    and self.check_eventCode_conformity() and self.check_eventLevel_conformity()
                    and self.check_processed_conformity() and self.check_strEventDatetime_conformity()
                    and self.check_eventDatetimeIsoFormat_conformity()):
                attributesAreConform = True

        return attributesAreConform


    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "eventId":
                        self.eventId = updateData[key]
                        success = True

                    elif key == "eventType":
                        self.eventType = updateData[key]
                        success = True

                    elif key == "event":
                        self.event = updateData[key]
                        success = True

                    elif key == "subEvent":
                        self.subEvent = updateData[key]
                        success = True

                    elif key == "eventCode":
                        self.eventCode = updateData[key]
                        success = True

                    elif key == "eventLevel":
                        self.eventLevel = updateData[key]
                        success = True

                    elif key == "processed":
                        self.processed = updateData[key]
                        success = True

                    else:
                        pass

                if MainClass.update(self, updateData):
                    success = True

        return success


    """gestion methods"""
    def treat(self):
        success = False

        if self.readOnly == False:
            self.processed = True
            success = True

        return success

    def untreat(self):
        success = False

        if self.readOnly == False:
            self.processed = False
            success = True

        return success


    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'eventId': self.eventId,
                    'eventType': self.eventType,
                    'event': self.event,
                    'subEvent': self.subEvent,
                    'eventCode': self.eventCode,
                    'eventLevel': self.eventLevel,
                    'processed': self.processed,
                    'strEventDatetime': self.strEventDatetime,
                    'eventDatetimeIsoFormat': self.eventDatetimeIsoFormat
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.eventId = data['eventId']
                    self.eventType = data['eventType']
                    self.event = data['event']
                    self.subEvent = data['subEvent']
                    self.eventCode = data['eventCode']
                    self.eventLevel = data['eventLevel']
                    self.processed = data['processed']
                    self._eventDatetime = self.get_utc_datetime_from_iso_format(data['eventDatetimeIsoFormat'])

                    if MainClass.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False


                if not success:
                    self.__dict__.update(backup)

        return success


    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                eventId: {self.eventId}\n\
                eventType: {self.eventType}\n\
                event: {self.event}\n\
                subEvent: {self.subEvent}\n\
                eventCode: {self.eventCode}\n\
                eventLevel: {self.eventLevel}\n\
                processed: {self.processed}\n\
                strEventDatetime: {self.strEventDatetime}\n\
                eventDatetimeIsoFormat: {self.eventDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT