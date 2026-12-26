"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.systems.system import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all system event of the core"

class SystemEvent(ClassEvent):
    """
        class contained all basic information/functinality of all system event of the core:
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

                targetSystemName: str
                targetSystemMachine: str
                targetSystemComponentCount: int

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
                    targetId: id of the target system instance (int)
                    targetClassUuid: uuid of the target system instance (str)
                    targetClassName: class name of the target system instance (str)
                    targetClassId: class id of the target system instance (int)
                    targetClassCode: class code of the target system instance (int)

                target system information:
                    targetSystemName: systemName of the target system (str)
                    targetSystemMachine: systemMachine of the target system (str)
                    targetSystemComponentCount: number of components of the target system (int)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: SystemEvent)
                    __init_from_json__: method used for initialize the class from json value (return: SystemEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: SystemEvent)

                check methods:
                    check_targetSystemName_conformity: method used for check the conformity of the targetSystemName attribute (return: bool)
                    check_targetSystemMachine_conformity: method used for check the conformity of the targetSystemMachine attribute (return: bool)
                    check_targetSystemComponentCount_conformity: method used for check the conformity of the targetSystemComponentCount attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and system information from a System instance, refuse other instance (return: bool)
                    set_target_from_system: method used for set target class and system information from a System instance (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, targetSystemName: str = "", targetSystemMachine: str = "", targetSystemComponentCount: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "systemEvent", event: str = "system event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "SystemEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetSystemName, str):
                if self.check_attribute_type_conformity(targetSystemMachine, str):
                    if self.check_attribute_type_conformity(targetSystemComponentCount, int):
                        self._targetSystemName = targetSystemName
                        self._targetSystemMachine = targetSystemMachine
                        self._targetSystemComponentCount = targetSystemComponentCount
                    else:
                        raise TypeError("targetSystemComponentCount must be int")
                else:
                    raise TypeError("targetSystemMachine must be str")
            else:
                raise TypeError("targetSystemName must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    SystemEvent
        """
        self = False

        try:
            if SystemEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = SystemEvent(
                        id=data["id"],
                        targetSystemName=data["targetSystemName"],
                        targetSystemMachine=data["targetSystemMachine"],
                        targetSystemComponentCount=data["targetSystemComponentCount"],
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
                    SystemEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = SystemEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    SystemEvent
        """
        self = dictData = False

        try:
            if SystemEvent.check_attribute_type_conformity(data, bytes):
                self = SystemEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def targetSystemName(self):
        return self._targetSystemName

    @targetSystemName.setter
    def targetSystemName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetSystemName = value
                self.update_update_informations()
            else:
                raise TypeError("targetSystemName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetSystemMachine(self):
        return self._targetSystemMachine

    @targetSystemMachine.setter
    def targetSystemMachine(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetSystemMachine = value
                self.update_update_informations()
            else:
                raise TypeError("targetSystemMachine must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetSystemComponentCount(self):
        return self._targetSystemComponentCount

    @targetSystemComponentCount.setter
    def targetSystemComponentCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetSystemComponentCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetSystemComponentCount must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetSystemName_conformity(self):
        targetSystemNameIsConform = False

        if self.check_attribute_type_conformity(self.targetSystemName, str):
            targetSystemNameIsConform = True

        return targetSystemNameIsConform

    def check_targetSystemMachine_conformity(self):
        targetSystemMachineIsConform = False

        if self.check_attribute_type_conformity(self.targetSystemMachine, str):
            targetSystemMachineIsConform = True

        return targetSystemMachineIsConform

    def check_targetSystemComponentCount_conformity(self):
        targetSystemComponentCountIsConform = False

        if self.check_attribute_type_conformity(self.targetSystemComponentCount, int):
            targetSystemComponentCountIsConform = True

        return targetSystemComponentCountIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetSystemName_conformity()
                    and self.check_targetSystemMachine_conformity()
                    and self.check_targetSystemComponentCount_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: System):
        """
            method used for set target class and system information from a System instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, System):
                if self.set_target_from_system(instance):
                    success = True

        return success

    def set_target_from_system(self, targetSystem: System):
        """
            method used for set target class and system information from a System instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetSystem, System):
                if targetSystem.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetSystem):
                        self.targetSystemName = targetSystem.systemName
                        self.targetSystemMachine = targetSystem.systemMachine
                        self.targetSystemComponentCount = len(targetSystem.systemComponents)
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetSystemName":
                        self.targetSystemName = updateData[key]
                        success = True

                    elif key == "targetSystemMachine":
                        self.targetSystemMachine = updateData[key]
                        success = True

                    elif key == "targetSystemComponentCount":
                        self.targetSystemComponentCount = updateData[key]
                        success = True

                    else:
                        pass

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
                    'targetSystemName': self.targetSystemName,
                    'targetSystemMachine': self.targetSystemMachine,
                    'targetSystemComponentCount': self.targetSystemComponentCount
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetSystemName = data['targetSystemName']
                    self.targetSystemMachine = data['targetSystemMachine']
                    self.targetSystemComponentCount = data['targetSystemComponentCount']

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
                targetSystemName: {self.targetSystemName}\n\
                targetSystemMachine: {self.targetSystemMachine}\n\
                targetSystemComponentCount: {self.targetSystemComponentCount}\n")
        else:
            return NOT_CONFORM_TEXT
