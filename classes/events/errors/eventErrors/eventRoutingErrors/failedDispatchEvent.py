"""extra import"""

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventRoutingError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of failed dispatch event error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a failed dispatch event error"

class FailedDispatchEvent(EventRoutingError):
    """
        class contained all basic information/functinality of a failed dispatch event error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                EventEvent
                EventRoutingEvent
                EventError
                EventRoutingError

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

                busName: str
                handlerName: str
                routingAction: str
                routingReason: str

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
                    targetId: id of the target event whose dispatch failed (int)
                    targetClassUuid: uuid of the event whose dispatch failed (str)
                    targetClassName: class name of the event whose dispatch failed (str)
                    targetClassId: class id of the event whose dispatch failed (int)
                    targetClassCode: class code of the event whose dispatch failed (int)

                target event information:
                    targetEventId: eventId of the target event (int)
                    targetEventType: eventType of the target event (str)
                    targetEventName: event label of the target event (str)
                    targetEventCode: eventCode of the target event (int)

                routing information:
                    busName: name of the bus who carries the event (str)
                    handlerName: name of the handler concerned by the dispatch, empty if the event is for all the bus (str)
                    routingAction: routing operation that failed (str: dispatch)
                    routingReason: reason of the failure (str)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: FailedDispatchEvent)
                    __init_from_json__: method used for initialize the class from json value (return: FailedDispatchEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: FailedDispatchEvent)
    """

    def __init__(self, busName: str = "", handlerName: str = "", routingAction: str = "dispatch", routingReason: str = "", targetEventId: int = 0, targetEventType: str = "", targetEventName: str = "", targetEventCode: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "eventRoutingError", event: str = "failed dispatch event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_FAILURE, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "FailedDispatchEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "FailedDispatchEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            EventRoutingError.__init__(self,
                                       busName=busName,
                                       handlerName=handlerName,
                                       routingAction=routingAction,
                                       routingReason=routingReason,
                                       targetEventId=targetEventId,
                                       targetEventType=targetEventType,
                                       targetEventName=targetEventName,
                                       targetEventCode=targetEventCode,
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
        except Exception as error:
            raise error
        
    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    FailedDispatchEvent
        """
        self = False

        try:
            if FailedDispatchEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = FailedDispatchEvent(
                        id=data["id"],
                        busName=data["busName"],
                        handlerName=data["handlerName"],
                        routingAction=data["routingAction"],
                        routingReason=data["routingReason"],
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
                    FailedDispatchEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = FailedDispatchEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    FailedDispatchEvent
        """
        self = dictData = False

        try:
            if FailedDispatchEvent.check_attribute_type_conformity(data, bytes):
                self = FailedDispatchEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self