"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentChecksumVerified import *
from classes.events.folderEvents.folderAccessEvents.folderChecksumVerified import *
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageAccessEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system stockage checksum verified event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a system stockage checksum verified event"

class SystemStockageChecksumVerified(SystemComponentChecksumVerified, FolderChecksumVerified, SystemStockageAccessEvent):
    """
        class contained all basic information/functinality of a system stockage checksum verified event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassAccessEvent
                SystemComponentEvent
                SystemComponentAccessEvent
                SystemComponentChecksumVerified
                FolderEvent
                FolderAccessEvent
                FolderChecksumVerified
                SystemStockageEvent
                SystemStockageAccessEvent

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

                targetFolderPath: str
                targetFolderName: str
                targetFolderSize: int
                targetFolderFileCount: int
                targetStockageTotalMemory: int
                targetStockageAvailableMemory: int
                targetStockageUsagePercentage: float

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
                    targetId: id of the target system stockage whose checksum was verified (int)
                    targetClassUuid: uuid of the system stockage whose checksum was verified (str)
                    targetClassName: class name of the system stockage whose checksum was verified (str)
                    targetClassId: class id of the system stockage whose checksum was verified (int)
                    targetClassCode: class code of the system stockage whose checksum was verified (int)

                target system component information:
                    targetComponentName: componentName of the target system stockage (str)
                    targetComponentType: componentType of the target system stockage (str)
                    targetSystemId: systemId of the target system stockage (int)

                target folder information:
                    targetFolderPath: folderPath of the target system stockage (str)
                    targetFolderName: folderName of the target system stockage (str)
                    targetFolderSize: folderSize of the target system stockage (-1: content not analyzed) (int)
                    targetFolderFileCount: folderFileCount of the target system stockage (-1: content not analyzed) (int)

                target system stockage information:
                    targetStockageTotalMemory: stockageTotalMemory of the target system stockage, in bytes (-1: unknown) (int)
                    targetStockageAvailableMemory: stockageAvailableMemory of the target system stockage, in bytes (-1: unknown) (int)
                    targetStockageUsagePercentage: stockageUsagePercentage of the target system stockage (-1.0: unknown) (float)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: SystemStockageChecksumVerified)
                    __init_from_json__: method used for initialize the class from json value (return: SystemStockageChecksumVerified)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: SystemStockageChecksumVerified)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                verify methods:
                    verify_instance_checksum: method used for verify a SystemStockage instance checksum and populate data (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, isValid: bool = True, accessorName: str = "", accessType: str = "verify", targetFolderPath: str = "", targetFolderName: str = "", targetFolderSize: int = -1, targetFolderFileCount: int = -1, targetStockageTotalMemory: int = -1, targetStockageAvailableMemory: int = -1, targetStockageUsagePercentage: float = -1.0, targetComponentName: str = "", targetComponentType: str = "", targetSystemId: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "systemStockageAccessEvent", event: str = "system stockage checksum verified", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "SystemStockageChecksumVerified", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemStockageChecksumVerified", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemComponentChecksumVerified.__init__(self,
                                                     isValid=isValid,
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

            if self.check_attribute_type_conformity(targetFolderPath, str):
                if self.check_attribute_type_conformity(targetFolderName, str):
                    if self.check_attribute_type_conformity(targetFolderSize, int):
                        if self.check_attribute_type_conformity(targetFolderFileCount, int):
                            if self.check_attribute_type_conformity(targetStockageTotalMemory, int):
                                if self.check_attribute_type_conformity(targetStockageAvailableMemory, int):
                                    if self.check_attribute_type_conformity(targetStockageUsagePercentage, (int, float)):
                                        self._targetFolderPath = targetFolderPath
                                        self._targetFolderName = targetFolderName
                                        self._targetFolderSize = targetFolderSize
                                        self._targetFolderFileCount = targetFolderFileCount
                                        self._targetStockageTotalMemory = targetStockageTotalMemory
                                        self._targetStockageAvailableMemory = targetStockageAvailableMemory
                                        self._targetStockageUsagePercentage = targetStockageUsagePercentage
                                    else:
                                        raise TypeError("targetStockageUsagePercentage must be int or float")
                                else:
                                    raise TypeError("targetStockageAvailableMemory must be int")
                            else:
                                raise TypeError("targetStockageTotalMemory must be int")
                        else:
                            raise TypeError("targetFolderFileCount must be int")
                    else:
                        raise TypeError("targetFolderSize must be int")
                else:
                    raise TypeError("targetFolderName must be str")
            else:
                raise TypeError("targetFolderPath must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    SystemStockageChecksumVerified
        """
        self = False

        try:
            if SystemStockageChecksumVerified.check_attribute_type_conformity(data, dict):
                try:
                    self = SystemStockageChecksumVerified(
                        id=data["id"],
                        isValid=data["isValid"],
                        accessorName=data["accessorName"],
                        accessType=data["accessType"],
                        targetFolderPath=data["targetFolderPath"],
                        targetFolderName=data["targetFolderName"],
                        targetFolderSize=data["targetFolderSize"],
                        targetFolderFileCount=data["targetFolderFileCount"],
                        targetStockageTotalMemory=data["targetStockageTotalMemory"],
                        targetStockageAvailableMemory=data["targetStockageAvailableMemory"],
                        targetStockageUsagePercentage=data["targetStockageUsagePercentage"],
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
                        description=data["description"],
                        extraData=data["extraData"],
                        classId=data["classId"],
                        classLevel=data["classLevel"],
                        classCode=data["classCode"],
                        className=data["className"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        classDescription=data["classDescription"],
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
                    SystemStockageChecksumVerified
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = SystemStockageChecksumVerified.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    SystemStockageChecksumVerified
        """
        self = dictData = False

        try:
            if SystemStockageChecksumVerified.check_attribute_type_conformity(data, bytes):
                self = SystemStockageChecksumVerified.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if SystemComponentChecksumVerified.check_attributes_conformity(self):
            if (self.check_targetFolderPath_conformity()
                    and self.check_targetFolderName_conformity()
                    and self.check_targetFolderSize_conformity()
                    and self.check_targetFolderFileCount_conformity()
                    and self.check_targetStockageTotalMemory_conformity()
                    and self.check_targetStockageAvailableMemory_conformity()
                    and self.check_targetStockageUsagePercentage_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """verify methods"""
    def verify_instance_checksum(self, instance: SystemStockage, expectedChecksum: str):
        """
            method used for verify a SystemStockage instance checksum and populate data

                return:
                    bool
        """
        success = False

        if isinstance(instance, SystemStockage):
            if SystemComponentChecksumVerified.verify_instance_checksum(self, instance, expectedChecksum):
                success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetFolderPath":
                        self.targetFolderPath = updateData[key]
                        success = True

                    elif key == "targetFolderName":
                        self.targetFolderName = updateData[key]
                        success = True

                    elif key == "targetFolderSize":
                        self.targetFolderSize = updateData[key]
                        success = True

                    elif key == "targetFolderFileCount":
                        self.targetFolderFileCount = updateData[key]
                        success = True

                    elif key == "targetStockageTotalMemory":
                        self.targetStockageTotalMemory = updateData[key]
                        success = True

                    elif key == "targetStockageAvailableMemory":
                        self.targetStockageAvailableMemory = updateData[key]
                        success = True

                    elif key == "targetStockageUsagePercentage":
                        self.targetStockageUsagePercentage = updateData[key]
                        success = True

                    else:
                        pass

                if SystemComponentChecksumVerified.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = SystemComponentChecksumVerified.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetFolderPath': self.targetFolderPath,
                    'targetFolderName': self.targetFolderName,
                    'targetFolderSize': self.targetFolderSize,
                    'targetFolderFileCount': self.targetFolderFileCount,
                    'targetStockageTotalMemory': self.targetStockageTotalMemory,
                    'targetStockageAvailableMemory': self.targetStockageAvailableMemory,
                    'targetStockageUsagePercentage': self.targetStockageUsagePercentage
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetFolderPath = data['targetFolderPath']
                    self.targetFolderName = data['targetFolderName']
                    self.targetFolderSize = data['targetFolderSize']
                    self.targetFolderFileCount = data['targetFolderFileCount']
                    self.targetStockageTotalMemory = data['targetStockageTotalMemory']
                    self.targetStockageAvailableMemory = data['targetStockageAvailableMemory']
                    self.targetStockageUsagePercentage = data['targetStockageUsagePercentage']

                    if SystemComponentChecksumVerified.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{SystemComponentChecksumVerified.__str__(self)}\
                targetFolderPath: {self.targetFolderPath}\n\
                targetFolderName: {self.targetFolderName}\n\
                targetFolderSize: {self.targetFolderSize}\n\
                targetFolderFileCount: {self.targetFolderFileCount}\n\
                targetStockageTotalMemory: {self.targetStockageTotalMemory}\n\
                targetStockageAvailableMemory: {self.targetStockageAvailableMemory}\n\
                targetStockageUsagePercentage: {self.targetStockageUsagePercentage}\n")
        else:
            return NOT_CONFORM_TEXT
