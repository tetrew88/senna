"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.registries.classRegistry import *

"""basic values"""
BASIC_DESCRIPTION = "instance of class registry event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all class registry event of the core"

class ClassRegistryEvent(ClassEvent):
    """
        class contained all basic information/functionality of all class registry event of the core:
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

                targetRegistryClassesCount: int
                targetRegistryModClassesCount: int
                targetRegistryIsLocked: bool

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
                    targetId: id of the target class registry instance (int)
                    targetClassUuid: uuid of the target class registry instance (str)
                    targetClassName: class name of the target class registry instance (str)
                    targetClassId: class id of the target class registry instance (int)
                    targetClassCode: class code of the target class registry instance (int)

                target class registry information:
                    targetRegistryClassesCount: classesCount of the target registry (int)
                    targetRegistryModClassesCount: modClassesCount of the target registry (int)
                    targetRegistryIsLocked: readOnly of the target registry, a locked registry refuses to add or remove a class (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ClassRegistryEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ClassRegistryEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ClassRegistryEvent)

                check methods:
                    check_targetRegistryClassesCount_conformity: method used for check the conformity of the targetRegistryClassesCount attribute (return: bool)
                    check_targetRegistryModClassesCount_conformity: method used for check the conformity of the targetRegistryModClassesCount attribute (return: bool)
                    check_targetRegistryIsLocked_conformity: method used for check the conformity of the targetRegistryIsLocked attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and class registry information from a ClassRegistry instance, refuse other instance (return: bool)
                    set_target_from_registry: method used for set target class and class registry information from a ClassRegistry instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetRegistryClassesCount: int = 0, targetRegistryModClassesCount: int = 0, targetRegistryIsLocked: bool = False, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "classRegistryEvent", event: str = "class registry event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ClassRegistryEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ClassRegistryEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetRegistryClassesCount, int):
                if self.check_attribute_type_conformity(targetRegistryModClassesCount, int):
                    if self.check_attribute_type_conformity(targetRegistryIsLocked, bool):
                        self._targetRegistryClassesCount = targetRegistryClassesCount
                        self._targetRegistryModClassesCount = targetRegistryModClassesCount
                        self._targetRegistryIsLocked = targetRegistryIsLocked
                    else:
                        raise TypeError("targetRegistryIsLocked must be bool")
                else:
                    raise TypeError("targetRegistryModClassesCount must be int")
            else:
                raise TypeError("targetRegistryClassesCount must be int")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetRegistryClassesCount(self):
        return self._targetRegistryClassesCount

    @targetRegistryClassesCount.setter
    def targetRegistryClassesCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetRegistryClassesCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetRegistryClassesCount must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetRegistryModClassesCount(self):
        return self._targetRegistryModClassesCount

    @targetRegistryModClassesCount.setter
    def targetRegistryModClassesCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetRegistryModClassesCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetRegistryModClassesCount must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetRegistryIsLocked(self):
        return self._targetRegistryIsLocked

    @targetRegistryIsLocked.setter
    def targetRegistryIsLocked(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetRegistryIsLocked = value
                self.update_update_informations()
            else:
                raise TypeError("targetRegistryIsLocked must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetRegistryClassesCount_conformity(self):
        """
            method used for check the targetRegistryClassesCount attribute conformity

                return:
                    bool
        """
        targetRegistryClassesCountIsConform = False

        if self.check_attribute_type_conformity(self.targetRegistryClassesCount, int):
            targetRegistryClassesCountIsConform = True

        return targetRegistryClassesCountIsConform

    def check_targetRegistryModClassesCount_conformity(self):
        """
            method used for check the targetRegistryModClassesCount attribute conformity

                return:
                    bool
        """
        targetRegistryModClassesCountIsConform = False

        if self.check_attribute_type_conformity(self.targetRegistryModClassesCount, int):
            targetRegistryModClassesCountIsConform = True

        return targetRegistryModClassesCountIsConform

    def check_targetRegistryIsLocked_conformity(self):
        """
            method used for check the targetRegistryIsLocked attribute conformity

                return:
                    bool
        """
        targetRegistryIsLockedIsConform = False

        if self.check_attribute_type_conformity(self.targetRegistryIsLocked, bool):
            targetRegistryIsLockedIsConform = True

        return targetRegistryIsLockedIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetRegistryClassesCount_conformity()
                    and self.check_targetRegistryModClassesCount_conformity()
                    and self.check_targetRegistryIsLocked_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: ClassRegistry):
        """
            method used for set target class and class registry information from a ClassRegistry instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, ClassRegistry):
                if self.set_target_from_registry(instance):
                    success = True

        return success

    def set_target_from_registry(self, targetRegistry: ClassRegistry):
        """
            method used for set target class and class registry information from a ClassRegistry instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetRegistry, ClassRegistry):
                if targetRegistry.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetRegistry):
                        self.targetRegistryClassesCount = targetRegistry.classesCount
                        self.targetRegistryModClassesCount = targetRegistry.modClassesCount
                        self.targetRegistryIsLocked = targetRegistry.readOnly
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetRegistryClassesCount":
                        self.targetRegistryClassesCount = updateData[key]
                        success = True

                    elif key == "targetRegistryModClassesCount":
                        self.targetRegistryModClassesCount = updateData[key]
                        success = True

                    elif key == "targetRegistryIsLocked":
                        self.targetRegistryIsLocked = updateData[key]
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
                    'targetRegistryClassesCount': self.targetRegistryClassesCount,
                    'targetRegistryModClassesCount': self.targetRegistryModClassesCount,
                    'targetRegistryIsLocked': self.targetRegistryIsLocked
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
                    self.targetRegistryClassesCount = data['targetRegistryClassesCount']
                    self.targetRegistryModClassesCount = data['targetRegistryModClassesCount']
                    self.targetRegistryIsLocked = data['targetRegistryIsLocked']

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
                targetRegistryClassesCount: {self.targetRegistryClassesCount}\n\
                targetRegistryModClassesCount: {self.targetRegistryModClassesCount}\n\
                targetRegistryIsLocked: {self.targetRegistryIsLocked}\n")
        else:
            return NOT_CONFORM_TEXT
