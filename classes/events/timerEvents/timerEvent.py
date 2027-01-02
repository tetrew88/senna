"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.timers.timer import *

"""basic values"""
BASIC_DESCRIPTION = "instance of timer event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all timer event of the core"

class TimerEvent(ClassEvent):
    """
        class contained all basic information/functionality of all timer event of the core:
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

                targetTimerName: str
                targetTimerState: str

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
                    eventCode: code of the event, see the error code values of globalValues (int (0: no code))
                    eventLevel: level of the event (int (0: default, 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed, see treat and untreat (bool)

                target information:
                    targetId: id of the target timer instance (int)
                    targetClassUuid: uuid of the target timer instance (str)
                    targetClassName: class name of the target timer instance (str)
                    targetClassId: class id of the target timer instance (int)
                    targetClassCode: class code of the target timer instance (int)

                target timer information:
                    targetTimerName: timerName of the target timer (str)
                    targetTimerState: timerState of the target timer (str: ready, running, paused, finished)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TimerEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TimerEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TimerEvent)

                check methods:
                    check_targetTimerName_conformity: method used for check the conformity of the targetTimerName attribute (return: bool)
                    check_targetTimerState_conformity: method used for check the conformity of the targetTimerState attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and timer information from a Timer instance, refuse other instance (return: bool)
                    set_target_from_timer: method used for set target class and timer information from a Timer instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetTimerName: str = "", targetTimerState: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "timerEvent", event: str = "timer event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "TimerEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TimerEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetTimerName, str):
                if self.check_attribute_type_conformity(targetTimerState, str):
                    self._targetTimerName = targetTimerName
                    self._targetTimerState = targetTimerState
                else:
                    raise TypeError("targetTimerState must be str")
            else:
                raise TypeError("targetTimerName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetTimerName(self):
        return self._targetTimerName

    @targetTimerName.setter
    def targetTimerName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetTimerName = value
                self.update_update_informations()
            else:
                raise TypeError("targetTimerName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetTimerState(self):
        return self._targetTimerState

    @targetTimerState.setter
    def targetTimerState(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetTimerState = value
                self.update_update_informations()
            else:
                raise TypeError("targetTimerState must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetTimerName_conformity(self):
        """
            method used for check the targetTimerName attribute conformity

                return:
                    bool
        """
        targetTimerNameIsConform = False

        if self.check_attribute_type_conformity(self.targetTimerName, str):
            targetTimerNameIsConform = True

        return targetTimerNameIsConform

    def check_targetTimerState_conformity(self):
        """
            method used for check the targetTimerState attribute conformity

                return:
                    bool
        """
        targetTimerStateIsConform = False

        if self.check_attribute_type_conformity(self.targetTimerState, str):
            targetTimerStateIsConform = True

        return targetTimerStateIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetTimerName_conformity()
                    and self.check_targetTimerState_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: Timer):
        """
            method used for set target class and timer information from a Timer instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Timer):
                if self.set_target_from_timer(instance):
                    success = True

        return success

    def set_target_from_timer(self, targetTimer: Timer):
        """
            method used for set target class and timer information from a Timer instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetTimer, Timer):
                if targetTimer.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetTimer):
                        self.targetTimerName = targetTimer.timerName
                        self.targetTimerState = targetTimer.timerState
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetTimerName":
                        self.targetTimerName = updateData[key]
                        success = True

                    elif key == "targetTimerState":
                        self.targetTimerState = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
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
                    'targetTimerName': self.targetTimerName,
                    'targetTimerState': self.targetTimerState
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
                    self.targetTimerName = data['targetTimerName']
                    self.targetTimerState = data['targetTimerState']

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
                targetTimerName: {self.targetTimerName}\n\
                targetTimerState: {self.targetTimerState}\n")
        else:
            return NOT_CONFORM_TEXT
