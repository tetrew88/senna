"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.event import *

"""basic values"""
BASIC_DESCRIPTION = "instance of class event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all class event of the core"

class ClassEvent(Event):
    """
        class contained all basic information/functionality of all class event of the core:
            heritage:
                MainClass
                Exception
                Event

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
                    targetId: id of the target element who raised the event (int)
                    targetClassUuid: uuid of the element who raise the event (str)
                    targetClassName: name of the class who raised the event (str)
                    targetClassId: id of the class who raised the event (int)
                    targetClassCode: code of the class who raised the event (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ClassEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ClassEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ClassEvent)

                check methods:
                    check_targetId_conformity: method used for check the conformity of the targetId attribute (return: bool)
                    check_targetClassUuid_conformity: method used for check the conformity of the targetClassUuid attribute (return: bool)
                    check_targetClassName_conformity: method used for check the conformity of the targetClassName attribute (return: bool)
                    check_targetClassId_conformity: method used for check the conformity of the targetClassId attribute (return: bool)
                    check_targetClassCode_conformity: method used for check the conformity of the targetClassCode attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target information from a MainClass instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "classEvent", event: str = "class event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ClassEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ClassEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Event.__init__(self,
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

            if self.check_attribute_type_conformity(targetId, int):
                if self.check_attribute_type_conformity(targetClassUuid, str):
                    if self.check_attribute_type_conformity(targetClassName, str):
                        if self.check_attribute_type_conformity(targetClassId, int):
                            if self.check_attribute_type_conformity(targetClassCode, int):
                                self._targetId = targetId
                                self._targetClassUuid = targetClassUuid
                                self._targetClassName = targetClassName
                                self._targetClassId = targetClassId
                                self._targetClassCode = targetClassCode
                            else:
                                raise TypeError("targetClassCode must be int")
                        else:
                            raise TypeError("targetClassId must be int")
                    else:
                        raise TypeError("targetClassName must be str")
                else:
                    raise TypeError("targetClassUuid must be str")
            else:
                raise TypeError("targetId must be int")

        except Exception as error:
            raise error


    ###Properties###
    @property
    def targetId(self):
        return self._targetId

    @targetId.setter
    def targetId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetId = value
                self.update_update_informations()
            else:
                raise TypeError("targetId must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetClassUuid(self):
        return self._targetClassUuid

    @targetClassUuid.setter
    def targetClassUuid(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetClassUuid = value
                self.update_update_informations()
            else:
                raise TypeError("targetClassUuid must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetClassName(self):
        return self._targetClassName

    @targetClassName.setter
    def targetClassName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetClassName = value
                self.update_update_informations()
            else:
                raise TypeError("targetClassName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetClassId(self):
        return self._targetClassId

    @targetClassId.setter
    def targetClassId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetClassId = value
                self.update_update_informations()
            else:
                raise TypeError("targetClassId must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetClassCode(self):
        return self._targetClassCode

    @targetClassCode.setter
    def targetClassCode(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetClassCode = value
                self.update_update_informations()
            else:
                raise TypeError("targetClassCode must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetId_conformity(self):
        """
            method used for check the targetId attribute conformity

                return:
                    bool
        """
        targetIdIsConform = False

        if self.check_attribute_type_conformity(self.targetId, int):
            targetIdIsConform = True

        return targetIdIsConform

    def check_targetClassUuid_conformity(self):
        """
            method used for check the targetClassUuid attribute conformity

                return:
                    bool
        """
        targetClassUuidIsConform = False

        if self.check_attribute_type_conformity(self.targetClassUuid, str):
            targetClassUuidIsConform = True

        return targetClassUuidIsConform

    def check_targetClassName_conformity(self):
        """
            method used for check the targetClassName attribute conformity

                return:
                    bool
        """
        targetClassNameIsConform = False

        if self.check_attribute_type_conformity(self.targetClassName, str):
            targetClassNameIsConform = True

        return targetClassNameIsConform

    def check_targetClassId_conformity(self):
        """
            method used for check the targetClassId attribute conformity

                return:
                    bool
        """
        targetClassIdIsConform = False

        if self.check_attribute_type_conformity(self.targetClassId, int):
            targetClassIdIsConform = True

        return targetClassIdIsConform

    def check_targetClassCode_conformity(self):
        """
            method used for check the targetClassCode attribute conformity

                return:
                    bool
        """
        targetClassCodeIsConform = False

        if self.check_attribute_type_conformity(self.targetClassCode, int):
            targetClassCodeIsConform = True

        return targetClassCodeIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if Event.check_attributes_conformity(self):
            if (self.check_targetId_conformity() and self.check_targetClassUuid_conformity()
                    and self.check_targetClassName_conformity() and self.check_targetClassId_conformity()
                    and self.check_targetClassCode_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: MainClass):
        """
            method used for set target information from a MainClass instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, MainClass):
                if instance.check_conformity():
                    self.targetId = instance.id
                    self.targetClassUuid = instance.uuid
                    self.targetClassName = instance.className
                    self.targetClassId = instance.classId
                    self.targetClassCode = instance.classCode
                    success = True

        return success


    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetId":
                        self.targetId = updateData[key]
                        success = True

                    elif key == "targetClassUuid":
                        self.targetClassUuid = updateData[key]
                        success = True

                    elif key == "targetClassName":
                        self.targetClassName = updateData[key]
                        success = True

                    elif key == "targetClassId":
                        self.targetClassId = updateData[key]
                        success = True

                    elif key == "targetClassCode":
                        self.targetClassCode = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if Event.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = Event.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetId': self.targetId,
                    'targetClassUuid': self.targetClassUuid,
                    'targetClassName': self.targetClassName,
                    'targetClassId': self.targetClassId,
                    'targetClassCode': self.targetClassCode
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
                    self.targetId = data['targetId']
                    self.targetClassUuid = data['targetClassUuid']
                    self.targetClassName = data['targetClassName']
                    self.targetClassId = data['targetClassId']
                    self.targetClassCode = data['targetClassCode']

                    if Event.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False


                if not success:
                    self.__dict__.update(backup)

        return success
    

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{Event.__str__(self)}\
                targetId: {self.targetId}\n\
                targetClassUuid: {self.targetClassUuid}\n\
                targetClassName: {self.targetClassName}\n\
                targetClassId: {self.targetClassId}\n\
                targetClassCode: {self.targetClassCode}\n")
        else:
            return NOT_CONFORM_TEXT
