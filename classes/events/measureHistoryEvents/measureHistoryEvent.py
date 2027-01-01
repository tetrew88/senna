"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.measureHistories.measureHistory import *

"""basic values"""
BASIC_DESCRIPTION = "instance of measure history event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all measure history event of the core"

class MeasureHistoryEvent(ClassEvent):
    """
        class contained all basic information/functionality of all measure history event of the core:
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

                targetMeasureHistoryType: str
                targetMeasureHistoryPointsCount: int
                targetMeasureHistoryUnit: str
                targetMeasureHistorySourceId: str
                targetMeasureHistorySourceName: str
                targetMeasureHistoryPlaceId: str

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
                    targetId: id of the target measure history instance (int)
                    targetClassUuid: uuid of the target measure history instance (str)
                    targetClassName: class name of the target measure history instance (str)
                    targetClassId: class id of the target measure history instance (int)
                    targetClassCode: class code of the target measure history instance (int)

                target measure history information:
                    targetMeasureHistoryType: measureHistoryType of the target measure history: what is measured (str)
                    targetMeasureHistoryPointsCount: measureHistoryPointsCount of the target measure history: number of points (int)
                    targetMeasureHistoryUnit: measureHistoryUnit of the target measure history (str)
                    targetMeasureHistorySourceId: measureHistorySourceId of the target measure history: what measures, example: the uuid of a device (str)
                    targetMeasureHistorySourceName: measureHistorySourceName of the target measure history (str)
                    targetMeasureHistoryPlaceId: measureHistoryPlaceId of the target measure history: place where the source was (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MeasureHistoryEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MeasureHistoryEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MeasureHistoryEvent)

                check methods:
                    check_targetMeasureHistoryType_conformity: method used for check the conformity of the targetMeasureHistoryType attribute (return: bool)
                    check_targetMeasureHistoryPointsCount_conformity: method used for check the conformity of the targetMeasureHistoryPointsCount attribute (return: bool)
                    check_targetMeasureHistoryUnit_conformity: method used for check the conformity of the targetMeasureHistoryUnit attribute (return: bool)
                    check_targetMeasureHistorySourceId_conformity: method used for check the conformity of the targetMeasureHistorySourceId attribute (return: bool)
                    check_targetMeasureHistorySourceName_conformity: method used for check the conformity of the targetMeasureHistorySourceName attribute (return: bool)
                    check_targetMeasureHistoryPlaceId_conformity: method used for check the conformity of the targetMeasureHistoryPlaceId attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and measure history information from a MeasureHistory instance, refuse other instance (return: bool)
                    set_target_from_measure_history: method used for set target class and measure history information from a MeasureHistory instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetMeasureHistoryType: str = "", targetMeasureHistoryPointsCount: int = 0, targetMeasureHistoryUnit: str = "", targetMeasureHistorySourceId: str = "", targetMeasureHistorySourceName: str = "", targetMeasureHistoryPlaceId: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "measureHistoryEvent", event: str = "measure history event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "MeasureHistoryEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MeasureHistoryEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetMeasureHistoryType, str):
                if self.check_attribute_type_conformity(targetMeasureHistoryPointsCount, int):
                    if self.check_attribute_type_conformity(targetMeasureHistoryUnit, str):
                        if self.check_attribute_type_conformity(targetMeasureHistorySourceId, str):
                            if self.check_attribute_type_conformity(targetMeasureHistorySourceName, str):
                                if self.check_attribute_type_conformity(targetMeasureHistoryPlaceId, str):
                                    self._targetMeasureHistoryType = targetMeasureHistoryType
                                    self._targetMeasureHistoryPointsCount = targetMeasureHistoryPointsCount
                                    self._targetMeasureHistoryUnit = targetMeasureHistoryUnit
                                    self._targetMeasureHistorySourceId = targetMeasureHistorySourceId
                                    self._targetMeasureHistorySourceName = targetMeasureHistorySourceName
                                    self._targetMeasureHistoryPlaceId = targetMeasureHistoryPlaceId
                                else:
                                    raise TypeError("targetMeasureHistoryPlaceId must be str")
                            else:
                                raise TypeError("targetMeasureHistorySourceName must be str")
                        else:
                            raise TypeError("targetMeasureHistorySourceId must be str")
                    else:
                        raise TypeError("targetMeasureHistoryUnit must be str")
                else:
                    raise TypeError("targetMeasureHistoryPointsCount must be int")
            else:
                raise TypeError("targetMeasureHistoryType must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetMeasureHistoryType(self):
        return self._targetMeasureHistoryType

    @targetMeasureHistoryType.setter
    def targetMeasureHistoryType(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetMeasureHistoryType = value
                self.update_update_informations()
            else:
                raise TypeError("targetMeasureHistoryType must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetMeasureHistoryPointsCount(self):
        return self._targetMeasureHistoryPointsCount

    @targetMeasureHistoryPointsCount.setter
    def targetMeasureHistoryPointsCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetMeasureHistoryPointsCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetMeasureHistoryPointsCount must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetMeasureHistoryUnit(self):
        return self._targetMeasureHistoryUnit

    @targetMeasureHistoryUnit.setter
    def targetMeasureHistoryUnit(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetMeasureHistoryUnit = value
                self.update_update_informations()
            else:
                raise TypeError("targetMeasureHistoryUnit must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetMeasureHistorySourceId(self):
        return self._targetMeasureHistorySourceId

    @targetMeasureHistorySourceId.setter
    def targetMeasureHistorySourceId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetMeasureHistorySourceId = value
                self.update_update_informations()
            else:
                raise TypeError("targetMeasureHistorySourceId must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetMeasureHistorySourceName(self):
        return self._targetMeasureHistorySourceName

    @targetMeasureHistorySourceName.setter
    def targetMeasureHistorySourceName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetMeasureHistorySourceName = value
                self.update_update_informations()
            else:
                raise TypeError("targetMeasureHistorySourceName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetMeasureHistoryPlaceId(self):
        return self._targetMeasureHistoryPlaceId

    @targetMeasureHistoryPlaceId.setter
    def targetMeasureHistoryPlaceId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetMeasureHistoryPlaceId = value
                self.update_update_informations()
            else:
                raise TypeError("targetMeasureHistoryPlaceId must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetMeasureHistoryType_conformity(self):
        """
            method used for check the targetMeasureHistoryType attribute conformity

                return:
                    bool
        """
        targetMeasureHistoryTypeIsConform = False

        if self.check_attribute_type_conformity(self.targetMeasureHistoryType, str):
            targetMeasureHistoryTypeIsConform = True

        return targetMeasureHistoryTypeIsConform

    def check_targetMeasureHistoryPointsCount_conformity(self):
        """
            method used for check the targetMeasureHistoryPointsCount attribute conformity

                return:
                    bool
        """
        targetMeasureHistoryPointsCountIsConform = False

        if self.check_attribute_type_conformity(self.targetMeasureHistoryPointsCount, int):
            targetMeasureHistoryPointsCountIsConform = True

        return targetMeasureHistoryPointsCountIsConform

    def check_targetMeasureHistoryUnit_conformity(self):
        """
            method used for check the targetMeasureHistoryUnit attribute conformity

                return:
                    bool
        """
        targetMeasureHistoryUnitIsConform = False

        if self.check_attribute_type_conformity(self.targetMeasureHistoryUnit, str):
            targetMeasureHistoryUnitIsConform = True

        return targetMeasureHistoryUnitIsConform

    def check_targetMeasureHistorySourceId_conformity(self):
        """
            method used for check the targetMeasureHistorySourceId attribute conformity

                return:
                    bool
        """
        targetMeasureHistorySourceIdIsConform = False

        if self.check_attribute_type_conformity(self.targetMeasureHistorySourceId, str):
            targetMeasureHistorySourceIdIsConform = True

        return targetMeasureHistorySourceIdIsConform

    def check_targetMeasureHistorySourceName_conformity(self):
        """
            method used for check the targetMeasureHistorySourceName attribute conformity

                return:
                    bool
        """
        targetMeasureHistorySourceNameIsConform = False

        if self.check_attribute_type_conformity(self.targetMeasureHistorySourceName, str):
            targetMeasureHistorySourceNameIsConform = True

        return targetMeasureHistorySourceNameIsConform

    def check_targetMeasureHistoryPlaceId_conformity(self):
        """
            method used for check the targetMeasureHistoryPlaceId attribute conformity

                return:
                    bool
        """
        targetMeasureHistoryPlaceIdIsConform = False

        if self.check_attribute_type_conformity(self.targetMeasureHistoryPlaceId, str):
            targetMeasureHistoryPlaceIdIsConform = True

        return targetMeasureHistoryPlaceIdIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetMeasureHistoryType_conformity()
                    and self.check_targetMeasureHistoryPointsCount_conformity()
                    and self.check_targetMeasureHistoryUnit_conformity()
                    and self.check_targetMeasureHistorySourceId_conformity()
                    and self.check_targetMeasureHistorySourceName_conformity()
                    and self.check_targetMeasureHistoryPlaceId_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: MeasureHistory):
        """
            method used for set target class and measure history information from a MeasureHistory instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, MeasureHistory):
                if self.set_target_from_measure_history(instance):
                    success = True

        return success

    def set_target_from_measure_history(self, targetMeasureHistory: MeasureHistory):
        """
            method used for set target class and measure history information from a MeasureHistory instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetMeasureHistory, MeasureHistory):
                if targetMeasureHistory.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetMeasureHistory):
                        self.targetMeasureHistoryType = targetMeasureHistory.measureHistoryType
                        self.targetMeasureHistoryPointsCount = targetMeasureHistory.measureHistoryPointsCount
                        self.targetMeasureHistoryUnit = targetMeasureHistory.measureHistoryUnit
                        self.targetMeasureHistorySourceId = targetMeasureHistory.measureHistorySourceId
                        self.targetMeasureHistorySourceName = targetMeasureHistory.measureHistorySourceName
                        self.targetMeasureHistoryPlaceId = targetMeasureHistory.measureHistoryPlaceId
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetMeasureHistoryType":
                        self.targetMeasureHistoryType = updateData[key]
                        success = True

                    elif key == "targetMeasureHistoryPointsCount":
                        self.targetMeasureHistoryPointsCount = updateData[key]
                        success = True

                    elif key == "targetMeasureHistoryUnit":
                        self.targetMeasureHistoryUnit = updateData[key]
                        success = True

                    elif key == "targetMeasureHistorySourceId":
                        self.targetMeasureHistorySourceId = updateData[key]
                        success = True

                    elif key == "targetMeasureHistorySourceName":
                        self.targetMeasureHistorySourceName = updateData[key]
                        success = True

                    elif key == "targetMeasureHistoryPlaceId":
                        self.targetMeasureHistoryPlaceId = updateData[key]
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
                    'targetMeasureHistoryType': self.targetMeasureHistoryType,
                    'targetMeasureHistoryPointsCount': self.targetMeasureHistoryPointsCount,
                    'targetMeasureHistoryUnit': self.targetMeasureHistoryUnit,
                    'targetMeasureHistorySourceId': self.targetMeasureHistorySourceId,
                    'targetMeasureHistorySourceName': self.targetMeasureHistorySourceName,
                    'targetMeasureHistoryPlaceId': self.targetMeasureHistoryPlaceId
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
                    self.targetMeasureHistoryType = data['targetMeasureHistoryType']
                    self.targetMeasureHistoryPointsCount = data['targetMeasureHistoryPointsCount']
                    self.targetMeasureHistoryUnit = data['targetMeasureHistoryUnit']
                    self.targetMeasureHistorySourceId = data['targetMeasureHistorySourceId']
                    self.targetMeasureHistorySourceName = data['targetMeasureHistorySourceName']
                    self.targetMeasureHistoryPlaceId = data['targetMeasureHistoryPlaceId']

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
                targetMeasureHistoryType: {self.targetMeasureHistoryType}\n\
                targetMeasureHistoryPointsCount: {self.targetMeasureHistoryPointsCount}\n\
                targetMeasureHistoryUnit: {self.targetMeasureHistoryUnit}\n\
                targetMeasureHistorySourceId: {self.targetMeasureHistorySourceId}\n\
                targetMeasureHistorySourceName: {self.targetMeasureHistorySourceName}\n\
                targetMeasureHistoryPlaceId: {self.targetMeasureHistoryPlaceId}\n")
        else:
            return NOT_CONFORM_TEXT
