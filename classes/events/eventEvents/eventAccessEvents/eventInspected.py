"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventAccessEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of event inspected event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an event inspected event"

class EventInspected(EventAccessEvent):
    """
        class contained all basic information/functinality of an event inspected event:
            heritage:
                MainClass
                Exception
                Event
                EventEvent
                EventAccessEvent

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
                    targetEventId: id of the target event inspected (int)
                    targetEventUuid: uuid of the target event inspected (str)
                    targetEventType: type of the target event inspected (str)
                    targetEventName: name of the target event inspected (str)
                    targetEventCode: code of the target event inspected (int)

                access information:
                    accessorName: name or identifier of the entity inspecting the event (str)
                    accessType: type of access performed (str: inspect)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: EventInspected)
                    __init_from_json__: method used for initialize the class from json value (return: EventInspected)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: EventInspected)
    """

    def __init__(self, accessorName: str = "", accessType: str = "inspect", targetEventId: int = 0, targetEventUuid: str = "", targetEventType: str = "", targetEventName: str = "", targetEventCode: int = 0, eventId: int = 0, eventType: str = "eventAccessEvent", event: str = "event inspected", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "EventInspected", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EventInspected", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = "senna core", timeToLive: int = 0, priority: int = 0):
        try:
            EventAccessEvent.__init__(self,
                                      accessorName=accessorName,
                                      accessType=accessType,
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
        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    EventInspected
        """
        self = False

        try:
            if EventInspected.check_attribute_type_conformity(data, dict):
                try:
                    self = EventInspected(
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
                    EventInspected
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = EventInspected.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    EventInspected
        """
        self = dictData = False

        try:
            if EventInspected.check_attribute_type_conformity(data, bytes):
                self = EventInspected.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self