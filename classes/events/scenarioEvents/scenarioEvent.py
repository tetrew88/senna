"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.homeAutomation.scenarios.scenario import *

"""basic values"""
BASIC_DESCRIPTION = "instance of scenario event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all scenario event of the core"

class ScenarioEvent(ClassEvent):
    """
        class contained all basic information/functionality of all scenario event of the core:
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

                targetScenarioName: str
                targetScenarioActionsCount: int
                targetScenarioState: str
                targetScenarioLastExecutionDatetimeIsoFormat: str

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
                    targetId: id of the target scenario instance (int)
                    targetClassUuid: uuid of the target scenario instance (str)
                    targetClassName: class name of the target scenario instance (str)
                    targetClassId: class id of the target scenario instance (int)
                    targetClassCode: class code of the target scenario instance (int)

                target scenario information:
                    targetScenarioName: scenarioName of the target scenario (str)
                    targetScenarioActionsCount: scenarioActionsCount of the target scenario (int)
                    targetScenarioState: scenarioState of the target scenario (str: waiting, running, succeeded, failed, stopped)
                    targetScenarioLastExecutionDatetimeIsoFormat: scenarioLastExecutionDatetimeIsoFormat of the target scenario, in UTC (str, "": never launched)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ScenarioEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ScenarioEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ScenarioEvent)

                check methods:
                    check_targetScenarioName_conformity: method used for check the conformity of the targetScenarioName attribute (return: bool)
                    check_targetScenarioActionsCount_conformity: method used for check the conformity of the targetScenarioActionsCount attribute (return: bool)
                    check_targetScenarioState_conformity: method used for check the conformity of the targetScenarioState attribute (return: bool)
                    check_targetScenarioLastExecutionDatetimeIsoFormat_conformity: method used for check the conformity of the targetScenarioLastExecutionDatetimeIsoFormat attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and scenario information from a Scenario instance, refuse other instance (return: bool)
                    set_target_from_scenario: method used for set target class and scenario information from a Scenario instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetScenarioName: str = "", targetScenarioActionsCount: int = 0, targetScenarioState: str = "", targetScenarioLastExecutionDatetimeIsoFormat: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "scenarioEvent", event: str = "scenario event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ScenarioEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ScenarioEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetScenarioName, str):
                if self.check_attribute_type_conformity(targetScenarioActionsCount, int):
                    if self.check_attribute_type_conformity(targetScenarioState, str):
                        if self.check_attribute_type_conformity(targetScenarioLastExecutionDatetimeIsoFormat, str):
                            self._targetScenarioName = targetScenarioName
                            self._targetScenarioActionsCount = targetScenarioActionsCount
                            self._targetScenarioState = targetScenarioState
                            self._targetScenarioLastExecutionDatetimeIsoFormat = targetScenarioLastExecutionDatetimeIsoFormat
                        else:
                            raise TypeError("targetScenarioLastExecutionDatetimeIsoFormat must be str")
                    else:
                        raise TypeError("targetScenarioState must be str")
                else:
                    raise TypeError("targetScenarioActionsCount must be int")
            else:
                raise TypeError("targetScenarioName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetScenarioName(self):
        return self._targetScenarioName

    @targetScenarioName.setter
    def targetScenarioName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetScenarioName = value
                self.update_update_informations()
            else:
                raise TypeError("targetScenarioName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetScenarioActionsCount(self):
        return self._targetScenarioActionsCount

    @targetScenarioActionsCount.setter
    def targetScenarioActionsCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetScenarioActionsCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetScenarioActionsCount must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetScenarioState(self):
        return self._targetScenarioState

    @targetScenarioState.setter
    def targetScenarioState(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetScenarioState = value
                self.update_update_informations()
            else:
                raise TypeError("targetScenarioState must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetScenarioLastExecutionDatetimeIsoFormat(self):
        return self._targetScenarioLastExecutionDatetimeIsoFormat

    @targetScenarioLastExecutionDatetimeIsoFormat.setter
    def targetScenarioLastExecutionDatetimeIsoFormat(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetScenarioLastExecutionDatetimeIsoFormat = value
                self.update_update_informations()
            else:
                raise TypeError("targetScenarioLastExecutionDatetimeIsoFormat must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetScenarioName_conformity(self):
        """
            method used for check the targetScenarioName attribute conformity

                return:
                    bool
        """
        targetScenarioNameIsConform = False

        if self.check_attribute_type_conformity(self.targetScenarioName, str):
            targetScenarioNameIsConform = True

        return targetScenarioNameIsConform

    def check_targetScenarioActionsCount_conformity(self):
        """
            method used for check the targetScenarioActionsCount attribute conformity

                return:
                    bool
        """
        targetScenarioActionsCountIsConform = False

        if self.check_attribute_type_conformity(self.targetScenarioActionsCount, int):
            targetScenarioActionsCountIsConform = True

        return targetScenarioActionsCountIsConform

    def check_targetScenarioState_conformity(self):
        """
            method used for check the targetScenarioState attribute conformity

                return:
                    bool
        """
        targetScenarioStateIsConform = False

        if self.check_attribute_type_conformity(self.targetScenarioState, str):
            targetScenarioStateIsConform = True

        return targetScenarioStateIsConform

    def check_targetScenarioLastExecutionDatetimeIsoFormat_conformity(self):
        """
            method used for check the targetScenarioLastExecutionDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        targetScenarioLastExecutionDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.targetScenarioLastExecutionDatetimeIsoFormat, str):
            targetScenarioLastExecutionDatetimeIsoFormatIsConform = True

        return targetScenarioLastExecutionDatetimeIsoFormatIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetScenarioName_conformity()
                    and self.check_targetScenarioActionsCount_conformity()
                    and self.check_targetScenarioState_conformity()
                    and self.check_targetScenarioLastExecutionDatetimeIsoFormat_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: Scenario):
        """
            method used for set target class and scenario information from a Scenario instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Scenario):
                if self.set_target_from_scenario(instance):
                    success = True

        return success

    def set_target_from_scenario(self, targetScenario: Scenario):
        """
            method used for set target class and scenario information from a Scenario instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetScenario, Scenario):
                if targetScenario.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetScenario):
                        self.targetScenarioName = targetScenario.scenarioName
                        self.targetScenarioActionsCount = targetScenario.scenarioActionsCount
                        self.targetScenarioState = targetScenario.scenarioState
                        self.targetScenarioLastExecutionDatetimeIsoFormat = targetScenario.scenarioLastExecutionDatetimeIsoFormat
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetScenarioName":
                        self.targetScenarioName = updateData[key]
                        success = True

                    elif key == "targetScenarioActionsCount":
                        self.targetScenarioActionsCount = updateData[key]
                        success = True

                    elif key == "targetScenarioState":
                        self.targetScenarioState = updateData[key]
                        success = True

                    elif key == "targetScenarioLastExecutionDatetimeIsoFormat":
                        self.targetScenarioLastExecutionDatetimeIsoFormat = updateData[key]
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
                    'targetScenarioName': self.targetScenarioName,
                    'targetScenarioActionsCount': self.targetScenarioActionsCount,
                    'targetScenarioState': self.targetScenarioState,
                    'targetScenarioLastExecutionDatetimeIsoFormat': self.targetScenarioLastExecutionDatetimeIsoFormat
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
                    self.targetScenarioName = data['targetScenarioName']
                    self.targetScenarioActionsCount = data['targetScenarioActionsCount']
                    self.targetScenarioState = data['targetScenarioState']
                    self.targetScenarioLastExecutionDatetimeIsoFormat = data['targetScenarioLastExecutionDatetimeIsoFormat']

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
                targetScenarioName: {self.targetScenarioName}\n\
                targetScenarioActionsCount: {self.targetScenarioActionsCount}\n\
                targetScenarioState: {self.targetScenarioState}\n\
                targetScenarioLastExecutionDatetimeIsoFormat: {self.targetScenarioLastExecutionDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT
