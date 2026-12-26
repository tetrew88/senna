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
        class contained all basic information/functinality of all class event of the core:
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
                    targetId: id of the target element who raised the event (int)
                    targetClassUuid: uuid of the element who raise the event (str)
                    targetClassName: name of the class who raised the event (str)
                    targetClassId: id of the class who raised the event (int)
                    targetClassCode: code of the class who raised the event (int)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: ClassEvent)
                    __init_from_json__: method used for initialize the class from json value (return: ClassEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: ClassEvent)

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
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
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


    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    ClassEvent
        """
        self = False

        try:
            if ClassEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = ClassEvent(
                        id=data["id"],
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
                    ClassEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = ClassEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    ClassEvent
        """
        self = dictData = False

        try:
            if ClassEvent.check_attribute_type_conformity(data, bytes):
                self = ClassEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self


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
        targetIdIsConform = False

        if self.check_attribute_type_conformity(self.targetId, int):
            targetIdIsConform = True

        return targetIdIsConform

    def check_targetClassUuid_conformity(self):
        targetClassUuidIsConform = False

        if self.check_attribute_type_conformity(self.targetClassUuid, str):
            targetClassUuidIsConform = True

        return targetClassUuidIsConform

    def check_targetClassName_conformity(self):
        targetClassNameIsConform = False

        if self.check_attribute_type_conformity(self.targetClassName, str):
            targetClassNameIsConform = True

        return targetClassNameIsConform

    def check_targetClassId_conformity(self):
        targetClassIdIsConform = False

        if self.check_attribute_type_conformity(self.targetClassId, int):
            targetClassIdIsConform = True

        return targetClassIdIsConform

    def check_targetClassCode_conformity(self):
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

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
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
