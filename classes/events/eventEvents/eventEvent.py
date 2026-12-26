"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of event event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all event event of the core"

class EventEvent(ClassEvent):
    """
        class contained all basic information/functinality of all event event of the core:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent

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

                targetId: int
                targetClassUuid: str
                targetClassName: str
                targetClassId: int
                targetClassCode: int

                targetEventId: int
                targetEventType: str
                targetEventName: str
                targetEventCode: int
                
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

                target information:
                    targetId: id of the target event instance (int)
                    targetClassUuid: uuid of the target event instance (str)
                    targetClassName: class name of the target event instance (str)
                    targetClassId: class id of the target event instance (int)
                    targetClassCode: class code of the target event instance (int)

                target event information:
                    targetEventId: eventId of the target event (int)
                    targetEventType: eventType of the target event (str)
                    targetEventName: event label of the target event (str)
                    targetEventCode: eventCode of the target event (int)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: EventEvent)
                    __init_from_json__: method used for initialize the class from json value (return: EventEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: EventEvent)

                check methods:
                    check_targetEventId_conformity: method used for check the conformity of the targetEventId attribute (return: bool)
                    check_targetEventType_conformity: method used for check the conformity of the targetEventType attribute (return: bool)
                    check_targetEventName_conformity: method used for check the conformity of the targetEventName attribute (return: bool)
                    check_targetEventCode_conformity: method used for check the conformity of the targetEventCode attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and event information from an Event instance, refuse other instance (return: bool)
                    set_target_from_event: method used for set target class and event information from an Event instance (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, targetEventId: int = 0, targetEventType: str = "", targetEventName: str = "", targetEventCode: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "eventEvent", event: str = "event event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "EventEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EventEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ClassEvent.__init__(self,
                                targetId=targetId,
                                targetClassUuid=targetClassUuid,
                                targetClassName=targetClassName,
                                targetClassId=targetClassId,
                                targetClassCode=targetClassCode,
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

            if self.check_attribute_type_conformity(targetEventId, int):
                if self.check_attribute_type_conformity(targetEventType, str):
                    if self.check_attribute_type_conformity(targetEventName, str):
                        if self.check_attribute_type_conformity(targetEventCode, int):
                            self._targetEventId = targetEventId
                            self._targetEventType = targetEventType
                            self._targetEventName = targetEventName
                            self._targetEventCode = targetEventCode
                        else:
                            raise TypeError("targetEventCode must be int")
                    else:
                        raise TypeError("targetEventName must be str")
                else:
                    raise TypeError("targetEventType must be str")
            else:
                raise TypeError("targetEventId must be int")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    EventEvent
        """
        self = False

        try:
            if EventEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = EventEvent(
                        id=data["id"],
                        targetEventId=data["targetEventId"],
                        targetEventType=data["targetEventType"],
                        targetEventName=data["targetEventName"],
                        targetEventCode=data["targetEventCode"],
                        targetId=data["targetId"],
                        targetClassUuid=data["targetClassUuid"],
                        targetClassName=data["targetClassName"],
                        targetClassId=data["targetClassId"],
                        targetClassCode=data["targetClassCode"],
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
                    EventEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = EventEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    EventEvent
        """
        self = dictData = False

        try:
            if EventEvent.check_attribute_type_conformity(data, bytes):
                self = EventEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def targetEventId(self):
        return self._targetEventId

    @targetEventId.setter
    def targetEventId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetEventId = value
                self.update_update_informations()
            else:
                raise TypeError("targetEventId must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetEventType(self):
        return self._targetEventType

    @targetEventType.setter
    def targetEventType(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetEventType = value
                self.update_update_informations()
            else:
                raise TypeError("targetEventType must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetEventName(self):
        return self._targetEventName

    @targetEventName.setter
    def targetEventName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetEventName = value
                self.update_update_informations()
            else:
                raise TypeError("targetEventName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetEventCode(self):
        return self._targetEventCode

    @targetEventCode.setter
    def targetEventCode(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetEventCode = value
                self.update_update_informations()
            else:
                raise TypeError("targetEventCode must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetEventId_conformity(self):
        targetEventIdIsConform = False

        if self.check_attribute_type_conformity(self.targetEventId, int):
            targetEventIdIsConform = True

        return targetEventIdIsConform

    def check_targetEventType_conformity(self):
        targetEventTypeIsConform = False

        if self.check_attribute_type_conformity(self.targetEventType, str):
            targetEventTypeIsConform = True

        return targetEventTypeIsConform

    def check_targetEventName_conformity(self):
        targetEventNameIsConform = False

        if self.check_attribute_type_conformity(self.targetEventName, str):
            targetEventNameIsConform = True

        return targetEventNameIsConform

    def check_targetEventCode_conformity(self):
        targetEventCodeIsConform = False

        if self.check_attribute_type_conformity(self.targetEventCode, int):
            targetEventCodeIsConform = True

        return targetEventCodeIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetEventId_conformity() and self.check_targetEventType_conformity()
                    and self.check_targetEventName_conformity() and self.check_targetEventCode_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: Event):
        """
            method used for set target class and event information from an Event instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Event):
                if self.set_target_from_event(instance):
                    success = True

        return success

    def set_target_from_event(self, targetEvent: Event):
        """
            method used for set target class and event information from an Event instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetEvent, Event):
                if targetEvent.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetEvent):
                        self.targetEventId = targetEvent.eventId
                        self.targetEventType = targetEvent.eventType
                        self.targetEventName = targetEvent.event
                        self.targetEventCode = targetEvent.eventCode
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetEventId":
                        self.targetEventId = updateData[key]
                        success = True

                    elif key == "targetEventType":
                        self.targetEventType = updateData[key]
                        success = True

                    elif key == "targetEventName":
                        self.targetEventName = updateData[key]
                        success = True

                    elif key == "targetEventCode":
                        self.targetEventCode = updateData[key]
                        success = True

                    else:
                        pass

                if ClassEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ClassEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetEventId': self.targetEventId,
                    'targetEventType': self.targetEventType,
                    'targetEventName': self.targetEventName,
                    'targetEventCode': self.targetEventCode
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetEventId = data['targetEventId']
                    self.targetEventType = data['targetEventType']
                    self.targetEventName = data['targetEventName']
                    self.targetEventCode = data['targetEventCode']

                    if ClassEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ClassEvent.__str__(self)}\
                targetEventId: {self.targetEventId}\n\
                targetEventType: {self.targetEventType}\n\
                targetEventName: {self.targetEventName}\n\
                targetEventCode: {self.targetEventCode}\n")
        else:
            return NOT_CONFORM_TEXT