"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentAccessEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system component checksum verified event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a system component checksum verified event"

class SystemComponentChecksumVerified(SystemComponentAccessEvent):
    """
        class contained all basic information/functinality of a system component checksum verified event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassAccessEvent
                SystemComponentEvent
                SystemComponentAccessEvent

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

                targetComponentName: str
                targetComponentType: str
                targetSystemId: int

                accessorName: str
                accessType: str
                isValid: bool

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
                    targetId: id of the target system component whose checksum was verified (int)
                    targetClassUuid: uuid of the system component whose checksum was verified (str)
                    targetClassName: class name of the system component whose checksum was verified (str)
                    targetClassId: class id of the system component whose checksum was verified (int)
                    targetClassCode: class code of the system component whose checksum was verified (int)

                target system component information:
                    targetComponentName: componentName of the target system component (str)
                    targetComponentType: componentType of the target system component (str)
                    targetSystemId: systemId of the target system component (int)

                access information:
                    accessorName: name or identifier of the entity verifying the checksum (str)
                    accessType: type of access performed (str: verify)
                    isValid: allow to know if the checksum verification succeeded (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: SystemComponentChecksumVerified)
                    __init_from_json__: method used for initialize the class from json value (return: SystemComponentChecksumVerified)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: SystemComponentChecksumVerified)

                check methods:
                    check_isValid_conformity: method used for check the conformity of the isValid attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                verify methods:
                    verify_instance_checksum: method used for verify a SystemComponent instance checksum and populate data (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, isValid: bool = True, accessorName: str = "", accessType: str = "verify", targetComponentName: str = "", targetComponentType: str = "", targetSystemId: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "systemComponentAccessEvent", event: str = "system component checksum verified", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "SystemComponentChecksumVerified", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemComponentChecksumVerified", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemComponentAccessEvent.__init__(self,
                                                accessorName=accessorName,
                                                accessType=accessType,
                                                targetComponentName=targetComponentName,
                                                targetComponentType=targetComponentType,
                                                targetSystemId=targetSystemId,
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

            if self.check_attribute_type_conformity(isValid, bool):
                self._isValid = isValid
            else:
                raise TypeError("isValid must be bool")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    SystemComponentChecksumVerified
        """
        self = False

        try:
            if SystemComponentChecksumVerified.check_attribute_type_conformity(data, dict):
                try:
                    self = SystemComponentChecksumVerified(
                        id=data["id"],
                        isValid=data["isValid"],
                        accessorName=data["accessorName"],
                        accessType=data["accessType"],
                        targetComponentName=data["targetComponentName"],
                        targetComponentType=data["targetComponentType"],
                        targetSystemId=data["targetSystemId"],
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
                    SystemComponentChecksumVerified
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = SystemComponentChecksumVerified.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    SystemComponentChecksumVerified
        """
        self = dictData = False

        try:
            if SystemComponentChecksumVerified.check_attribute_type_conformity(data, bytes):
                self = SystemComponentChecksumVerified.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def isValid(self):
        return self._isValid

    @isValid.setter
    def isValid(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._isValid = value
                self.update_update_informations()
            else:
                raise TypeError("isValid must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_isValid_conformity(self):
        isValidIsConform = False

        if self.check_attribute_type_conformity(self.isValid, bool):
            isValidIsConform = True

        return isValidIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if SystemComponentAccessEvent.check_attributes_conformity(self):
            if self.check_isValid_conformity():
                attributesAreConform = True

        return attributesAreConform

    """verify methods"""
    def verify_instance_checksum(self, instance: SystemComponent, expectedChecksum: str):
        """
            method used for verify a SystemComponent instance checksum and populate data

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, SystemComponent) and self.check_attribute_type_conformity(expectedChecksum, str):
                if instance.check_conformity():
                    if self.set_target_from_instance(instance):
                        self.isValid = (instance.checksum == expectedChecksum)
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "isValid":
                        self.isValid = updateData[key]
                        success = True

                    else:
                        pass

                if SystemComponentAccessEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = SystemComponentAccessEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'isValid': self.isValid
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.isValid = data['isValid']

                    if SystemComponentAccessEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{SystemComponentAccessEvent.__str__(self)}\
                isValid: {self.isValid}\n")
        else:
            return NOT_CONFORM_TEXT
