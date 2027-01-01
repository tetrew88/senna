"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.buses.bus import *

"""basic values"""
BASIC_DESCRIPTION = "instance of bus event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all bus event of the core"

class BusEvent(ClassEvent):
    """
        class contained all basic information/functionality of all bus event of the core:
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

                targetBusName: str
                targetBusSubscribersCount: int
                targetBusElementsCount: int
                targetBusIsRunning: bool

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
                    targetId: id of the target bus instance (int)
                    targetClassUuid: uuid of the target bus instance (str)
                    targetClassName: class name of the target bus instance (str)
                    targetClassId: class id of the target bus instance (int)
                    targetClassCode: class code of the target bus instance (int)

                target bus information:
                    targetBusName: busName of the target bus (str)
                    targetBusSubscribersCount: busSubscribersCount of the target bus (int)
                    targetBusElementsCount: busElementsCount of the target bus (int)
                    targetBusIsRunning: busIsRunning of the target bus (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: BusEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: BusEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: BusEvent)

                check methods:
                    check_targetBusName_conformity: method used for check the conformity of the targetBusName attribute (return: bool)
                    check_targetBusSubscribersCount_conformity: method used for check the conformity of the targetBusSubscribersCount attribute (return: bool)
                    check_targetBusElementsCount_conformity: method used for check the conformity of the targetBusElementsCount attribute (return: bool)
                    check_targetBusIsRunning_conformity: method used for check the conformity of the targetBusIsRunning attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and bus information from a Bus instance, refuse other instance (return: bool)
                    set_target_from_bus: method used for set target class and bus information from a Bus instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetBusName: str = "", targetBusSubscribersCount: int = 0, targetBusElementsCount: int = 0, targetBusIsRunning: bool = False, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "busEvent", event: str = "bus event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "BusEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BusEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetBusName, str):
                if self.check_attribute_type_conformity(targetBusSubscribersCount, int):
                    if self.check_attribute_type_conformity(targetBusElementsCount, int):
                        if self.check_attribute_type_conformity(targetBusIsRunning, bool):
                            self._targetBusName = targetBusName
                            self._targetBusSubscribersCount = targetBusSubscribersCount
                            self._targetBusElementsCount = targetBusElementsCount
                            self._targetBusIsRunning = targetBusIsRunning
                        else:
                            raise TypeError("targetBusIsRunning must be bool")
                    else:
                        raise TypeError("targetBusElementsCount must be int")
                else:
                    raise TypeError("targetBusSubscribersCount must be int")
            else:
                raise TypeError("targetBusName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetBusName(self):
        return self._targetBusName

    @targetBusName.setter
    def targetBusName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetBusName = value
                self.update_update_informations()
            else:
                raise TypeError("targetBusName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetBusSubscribersCount(self):
        return self._targetBusSubscribersCount

    @targetBusSubscribersCount.setter
    def targetBusSubscribersCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetBusSubscribersCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetBusSubscribersCount must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetBusElementsCount(self):
        return self._targetBusElementsCount

    @targetBusElementsCount.setter
    def targetBusElementsCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetBusElementsCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetBusElementsCount must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetBusIsRunning(self):
        return self._targetBusIsRunning

    @targetBusIsRunning.setter
    def targetBusIsRunning(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetBusIsRunning = value
                self.update_update_informations()
            else:
                raise TypeError("targetBusIsRunning must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetBusName_conformity(self):
        """
            method used for check the targetBusName attribute conformity

                return:
                    bool
        """
        targetBusNameIsConform = False

        if self.check_attribute_type_conformity(self.targetBusName, str):
            targetBusNameIsConform = True

        return targetBusNameIsConform

    def check_targetBusSubscribersCount_conformity(self):
        """
            method used for check the targetBusSubscribersCount attribute conformity

                return:
                    bool
        """
        targetBusSubscribersCountIsConform = False

        if self.check_attribute_type_conformity(self.targetBusSubscribersCount, int):
            targetBusSubscribersCountIsConform = True

        return targetBusSubscribersCountIsConform

    def check_targetBusElementsCount_conformity(self):
        """
            method used for check the targetBusElementsCount attribute conformity

                return:
                    bool
        """
        targetBusElementsCountIsConform = False

        if self.check_attribute_type_conformity(self.targetBusElementsCount, int):
            targetBusElementsCountIsConform = True

        return targetBusElementsCountIsConform

    def check_targetBusIsRunning_conformity(self):
        """
            method used for check the targetBusIsRunning attribute conformity

                return:
                    bool
        """
        targetBusIsRunningIsConform = False

        if self.check_attribute_type_conformity(self.targetBusIsRunning, bool):
            targetBusIsRunningIsConform = True

        return targetBusIsRunningIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetBusName_conformity()
                    and self.check_targetBusSubscribersCount_conformity()
                    and self.check_targetBusElementsCount_conformity()
                    and self.check_targetBusIsRunning_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: Bus):
        """
            method used for set target class and bus information from a Bus instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Bus):
                if self.set_target_from_bus(instance):
                    success = True

        return success

    def set_target_from_bus(self, targetBus: Bus):
        """
            method used for set target class and bus information from a Bus instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetBus, Bus):
                if targetBus.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetBus):
                        self.targetBusName = targetBus.busName
                        self.targetBusSubscribersCount = targetBus.busSubscribersCount
                        self.targetBusElementsCount = targetBus.busElementsCount
                        self.targetBusIsRunning = targetBus.busIsRunning
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetBusName":
                        self.targetBusName = updateData[key]
                        success = True

                    elif key == "targetBusSubscribersCount":
                        self.targetBusSubscribersCount = updateData[key]
                        success = True

                    elif key == "targetBusElementsCount":
                        self.targetBusElementsCount = updateData[key]
                        success = True

                    elif key == "targetBusIsRunning":
                        self.targetBusIsRunning = updateData[key]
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
                    'targetBusName': self.targetBusName,
                    'targetBusSubscribersCount': self.targetBusSubscribersCount,
                    'targetBusElementsCount': self.targetBusElementsCount,
                    'targetBusIsRunning': self.targetBusIsRunning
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
                    self.targetBusName = data['targetBusName']
                    self.targetBusSubscribersCount = data['targetBusSubscribersCount']
                    self.targetBusElementsCount = data['targetBusElementsCount']
                    self.targetBusIsRunning = data['targetBusIsRunning']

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
                targetBusName: {self.targetBusName}\n\
                targetBusSubscribersCount: {self.targetBusSubscribersCount}\n\
                targetBusElementsCount: {self.targetBusElementsCount}\n\
                targetBusIsRunning: {self.targetBusIsRunning}\n")
        else:
            return NOT_CONFORM_TEXT
