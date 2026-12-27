"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.eventEvents.eventEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of event routing event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an event routing event"

class EventRoutingEvent(EventEvent):
    """
        class contained all basic information/functionality of an event routing event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                EventEvent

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

                event informations:
                    eventId: id of the event (int)
                    eventType: type of the event, by default its family (str)
                    event: short text of what happened, it is also the message of the exception (str)
                    subEvent: free text used for give more precision on the event (str)
                    eventDatetime: datetime of the event, in UTC (datetime) (readonly)
                    strEventDatetime: text in the local time of the computer (str) (readonly)
                    eventDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)
                    eventCode: code of the event, see the error code values of globalValues.py (int (0: no code))
                    eventLevel: level of the event (int (0: default, 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed, see treat and untreat (bool)

                target information:
                    targetId: id of the target event who is routed (int)
                    targetClassUuid: uuid of the event who is routed (str)
                    targetClassName: class name of the event who is routed (str)
                    targetClassId: class id of the event who is routed (int)
                    targetClassCode: class code of the event who is routed (int)

                target event information:
                    targetEventId: eventId of the target event (int)
                    targetEventType: eventType of the target event (str)
                    targetEventName: event label of the target event (str)
                    targetEventCode: eventCode of the target event (int)

                routing information:
                    busName: name of the bus who carries the event (str)
                    handlerName: name of the handler concerned by the routing (str)
                    routingAction: routing operation performed (str: dispatch, route, filter, ignore, handle)
                    routingReason: reason of the routing decision (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EventRoutingEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EventRoutingEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EventRoutingEvent)

                check methods:
                    check_busName_conformity: method used for check the conformity of the busName attribute (return: bool)
                    check_handlerName_conformity: method used for check the conformity of the handlerName attribute (return: bool)
                    check_routingAction_conformity: method used for check the conformity of the routingAction attribute (return: bool)
                    check_routingReason_conformity: method used for check the conformity of the routingReason attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, busName: str = "", handlerName: str = "", routingAction: str = "", routingReason: str = "", targetEventId: int = 0, targetEventType: str = "", targetEventName: str = "", targetEventCode: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "eventRoutingEvent", event: str = "event routing event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "EventRoutingEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EventRoutingEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            EventEvent.__init__(self,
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

            if self.check_attribute_type_conformity(busName, str):
                if self.check_attribute_type_conformity(handlerName, str):
                    if self.check_attribute_type_conformity(routingAction, str):
                        if self.check_attribute_type_conformity(routingReason, str):
                            self._busName = busName
                            self._handlerName = handlerName
                            self._routingAction = routingAction
                            self._routingReason = routingReason
                        else:
                            raise TypeError("routingReason must be str")
                    else:
                        raise TypeError("routingAction must be str")
                else:
                    raise TypeError("handlerName must be str")
            else:
                raise TypeError("busName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def busName(self):
        return self._busName

    @busName.setter
    def busName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._busName = value
                self.update_update_informations()
            else:
                raise TypeError("busName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def handlerName(self):
        return self._handlerName

    @handlerName.setter
    def handlerName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._handlerName = value
                self.update_update_informations()
            else:
                raise TypeError("handlerName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def routingAction(self):
        return self._routingAction

    @routingAction.setter
    def routingAction(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._routingAction = value
                self.update_update_informations()
            else:
                raise TypeError("routingAction must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def routingReason(self):
        return self._routingReason

    @routingReason.setter
    def routingReason(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._routingReason = value
                self.update_update_informations()
            else:
                raise TypeError("routingReason must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_busName_conformity(self):
        """
            method used for check the busName attribute conformity

                return:
                    bool
        """
        busNameIsConform = False

        if self.check_attribute_type_conformity(self.busName, str):
            busNameIsConform = True

        return busNameIsConform

    def check_handlerName_conformity(self):
        """
            method used for check the handlerName attribute conformity

                return:
                    bool
        """
        handlerNameIsConform = False

        if self.check_attribute_type_conformity(self.handlerName, str):
            handlerNameIsConform = True

        return handlerNameIsConform

    def check_routingAction_conformity(self):
        """
            method used for check the routingAction attribute conformity

                return:
                    bool
        """
        routingActionIsConform = False

        if self.check_attribute_type_conformity(self.routingAction, str):
            routingActionIsConform = True

        return routingActionIsConform

    def check_routingReason_conformity(self):
        """
            method used for check the routingReason attribute conformity

                return:
                    bool
        """
        routingReasonIsConform = False

        if self.check_attribute_type_conformity(self.routingReason, str):
            routingReasonIsConform = True

        return routingReasonIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if EventEvent.check_attributes_conformity(self):
            if (self.check_busName_conformity() and self.check_handlerName_conformity()
                    and self.check_routingAction_conformity() and self.check_routingReason_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "busName":
                        self.busName = updateData[key]
                        success = True

                    elif key == "handlerName":
                        self.handlerName = updateData[key]
                        success = True

                    elif key == "routingAction":
                        self.routingAction = updateData[key]
                        success = True

                    elif key == "routingReason":
                        self.routingReason = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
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
                    'busName': self.busName,
                    'handlerName': self.handlerName,
                    'routingAction': self.routingAction,
                    'routingReason': self.routingReason
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.busName = data['busName']
                    self.handlerName = data['handlerName']
                    self.routingAction = data['routingAction']
                    self.routingReason = data['routingReason']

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
                busName: {self.busName}\n\
                handlerName: {self.handlerName}\n\
                routingAction: {self.routingAction}\n\
                routingReason: {self.routingReason}\n")
        else:
            return NOT_CONFORM_TEXT
