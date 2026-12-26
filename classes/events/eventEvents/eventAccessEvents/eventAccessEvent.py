"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.eventEvents.eventEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of event access event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an event access event"

class EventAccessEvent(EventEvent):
    """
        class contained all basic information/functinality of an event access event:
            heritage:
                MainClass
                Exception
                Event
                EventEvent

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

                targetEventId: int
                targetEventUuid: str
                targetEventType: str
                targetEventName: str
                targetEventCode: int

                accessorName: str
                accessType: str
                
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
                    eventDatetime: datetime of the event (datetime) (readonly)
                    strEventDatetime (str) (readonly)
                    eventDatetimeIsoFormat (str) (readonly)
                    eventCode: code of the event (int)
                    eventLevel: level of the event (int (0: default: 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed (bool)

                target event information:
                    targetEventId: id of the target event accessed (int)
                    targetEventUuid: uuid of the target event accessed (str)
                    targetEventType: type of the target event accessed (str)
                    targetEventName: name of the target event accessed (str)
                    targetEventCode: code of the target event accessed (int)

                access information:
                    accessorName: name or identifier of the entity accessing the event (str)
                    accessType: type of access performed (str: read, inspect, verify)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: EventAccessEvent)
                    __init_from_json__: method used for initialize the class from json value (return: EventAccessEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: EventAccessEvent)

                check methods:
                    check_accessorName_conformity: method used for check the conformity of the accessorName attribute (return: bool)
                    check_accessType_conformity: method used for check the conformity of the accessType attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, accessorName: str = "", accessType: str = "read", targetEventId: int = 0, targetEventUuid: str = "", targetEventType: str = "", targetEventName: str = "", targetEventCode: int = 0, eventId: int = 0, eventType: str = "eventAccessEvent", event: str = "event access event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "EventAccessEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EventAccessEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = "senna core", timeToLive: int = 0, priority: int = 0):
        try:
            EventEvent.__init__(self,
                                targetEventId=targetEventId,
                                targetEventUuid=targetEventUuid,
                                targetEventType=targetEventType,
                                targetEventName=targetEventName,
                                targetEventCode=targetEventCode,
                                eventId=eventId,
                                eventType=eventType,
                                event=event,
                                subEvent=subEvent,
                                eventDatetime=eventDatetime,
                                eventCode=eventCode,
                                eventLevel=eventLevel,
                                processed=processed,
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

            if self.check_attribute_type_conformity(accessorName, str):
                if self.check_attribute_type_conformity(accessType, str):
                    self._accessorName = accessorName
                    self._accessType = accessType
                else:
                    raise TypeError("accessType must be str")
            else:
                raise TypeError("accessorName must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    EventAccessEvent
        """
        self = False

        try:
            if EventAccessEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = EventAccessEvent(
                        id=data["id"],
                        accessorName=data["accessorName"],
                        accessType=data["accessType"],
                        targetEventId=data["targetEventId"],
                        targetEventUuid=data["targetEventUuid"],
                        targetEventType=data["targetEventType"],
                        targetEventName=data["targetEventName"],
                        targetEventCode=data["targetEventCode"],
                        eventId=data["eventId"],
                        eventType=data["eventType"],
                        event=data["event"],
                        subEvent=data["subEvent"],
                        eventDatetime=datetime.fromisoformat(data["eventDatetimeIsoFormat"]),
                        eventCode=data["eventCode"],
                        eventLevel=data["eventLevel"],
                        processed=data["processed"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        classId=data["classId"],
                        classCode=data["classCode"],
                        classLevel=data["classLevel"],
                        className=data["className"],
                        classDescription=data["classDescription"],
                        description=data["description"],
                        extraData=data["extraData"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        tags=data["tags"],
                        sourceName=data["sourceName"],
                        timeToLive=data["timeToLive"],
                        priority=data["priority"]
                    )
                    self.restore_identity(data)
                except Exception as error:
                    raise error
            else:
                raise TypeError("data must be dict")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_json__(data):
        """
            method used for init the class from a json value

                return:
                    EventAccessEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = EventAccessEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    EventAccessEvent
        """
        self = dictData = False

        try:
            if EventAccessEvent.check_attribute_type_conformity(data, bytes):
                self = EventAccessEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def accessorName(self):
        return self._accessorName

    @accessorName.setter
    def accessorName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._accessorName = value
                self.update_update_informations()
            else:
                raise TypeError("accessorName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def accessType(self):
        return self._accessType

    @accessType.setter
    def accessType(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._accessType = value
                self.update_update_informations()
            else:
                raise TypeError("accessType must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_accessorName_conformity(self):
        accessorNameIsConform = False

        if self.check_attribute_type_conformity(self.accessorName, str):
            accessorNameIsConform = True

        return accessorNameIsConform

    def check_accessType_conformity(self):
        accessTypeIsConform = False

        if self.check_attribute_type_conformity(self.accessType, str):
            accessTypeIsConform = True

        return accessTypeIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if EventEvent.check_attributes_conformity(self):
            if self.check_accessorName_conformity() and self.check_accessType_conformity():
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "accessorName":
                        self.accessorName = updateData[key]
                        success = True

                    elif key == "accessType":
                        self.accessType = updateData[key]
                        success = True

                    else:
                        pass

                if EventEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = EventEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'accessorName': self.accessorName,
                    'accessType': self.accessType
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.accessorName = data['accessorName']
                    self.accessType = data['accessType']

                    if EventEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False


                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{EventEvent.__str__(self)}\
                accessorName: {self.accessorName}\n\
                accessType: {self.accessType}\n")
        else:
            return "class not conform"