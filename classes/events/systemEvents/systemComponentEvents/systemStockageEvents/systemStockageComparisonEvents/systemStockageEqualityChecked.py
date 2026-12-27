"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentEqualityChecked import *
from classes.events.folderEvents.folderComparisonEvents.folderEqualityChecked import *
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageComparisonEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system stockage equality checked event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a system stockage equality checked event"

class SystemStockageEqualityChecked(SystemComponentEqualityChecked, FolderEqualityChecked, SystemStockageComparisonEvent):
    """
        class contained all basic information/functionality of a system stockage equality checked event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassComparisonEvent
                SystemComponentEvent
                SystemComponentComparisonEvent
                SystemComponentEqualityChecked
                FolderEvent
                FolderComparisonEvent
                FolderEqualityChecked
                SystemStockageEvent
                SystemStockageComparisonEvent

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

                comparedId: int
                comparedClassUuid: str
                comparedClassName: str
                comparedClassId: int
                comparedClassCode: int

                isEqual: bool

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
                    targetId: id of the primary target system stockage compared (int)
                    targetClassUuid: uuid of the primary target system stockage compared (str)
                    targetClassName: class name of the primary target system stockage compared (str)
                    targetClassId: class id of the primary target system stockage compared (int)
                    targetClassCode: class code of the primary target system stockage compared (int)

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

                compared information:
                    comparedId: id of the second system stockage compared (int)
                    comparedClassUuid: uuid of the second system stockage compared (str)
                    comparedClassName: class name of the second system stockage compared (str)
                    comparedClassId: class id of the second system stockage compared (int)
                    comparedClassCode: class code of the second system stockage compared (int)

                equality information:
                    isEqual: allow to know if both instances were equal (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: SystemStockageEqualityChecked)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: SystemStockageEqualityChecked)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: SystemStockageEqualityChecked)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                compare methods:
                    check_equality: method used for check equality between two SystemStockage instances and populate data (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, isEqual: bool = True, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetFolderPath: str = "", targetFolderName: str = "", targetFolderSize: int = -1, targetFolderFileCount: int = -1, targetStockageTotalMemory: int = -1, targetStockageAvailableMemory: int = -1, targetStockageUsagePercentage: float = -1.0, targetComponentName: str = "", targetComponentType: str = "", targetSystemId: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "systemStockageComparisonEvent", event: str = "system stockage equality checked", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "SystemStockageEqualityChecked", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemStockageEqualityChecked", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemComponentEqualityChecked.__init__(self,
                                                    isEqual=isEqual,
                                                    comparedId=comparedId,
                                                    comparedClassUuid=comparedClassUuid,
                                                    comparedClassName=comparedClassName,
                                                    comparedClassId=comparedClassId,
                                                    comparedClassCode=comparedClassCode,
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

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if SystemComponentEqualityChecked.check_attributes_conformity(self):
            if (self.check_targetFolderPath_conformity()
                    and self.check_targetFolderName_conformity()
                    and self.check_targetFolderSize_conformity()
                    and self.check_targetFolderFileCount_conformity()
                    and self.check_targetStockageTotalMemory_conformity()
                    and self.check_targetStockageAvailableMemory_conformity()
                    and self.check_targetStockageUsagePercentage_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """compare methods"""
    def check_equality(self, primaryInstance: SystemStockage, comparedInstance: SystemStockage):
        """
            method used for check equality between two SystemStockage instances and populate data

                return:
                    bool
        """
        success = False

        if isinstance(primaryInstance, SystemStockage) and isinstance(comparedInstance, SystemStockage):
            if SystemComponentEqualityChecked.check_equality(self, primaryInstance, comparedInstance):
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

                # the mother updates its own attributes
                if SystemComponentEqualityChecked.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = SystemComponentEqualityChecked.to_dict(self, excludeChecksum)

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
                    self.targetFolderPath = data['targetFolderPath']
                    self.targetFolderName = data['targetFolderName']
                    self.targetFolderSize = data['targetFolderSize']
                    self.targetFolderFileCount = data['targetFolderFileCount']
                    self.targetStockageTotalMemory = data['targetStockageTotalMemory']
                    self.targetStockageAvailableMemory = data['targetStockageAvailableMemory']
                    self.targetStockageUsagePercentage = data['targetStockageUsagePercentage']

                    if SystemComponentEqualityChecked.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{SystemComponentEqualityChecked.__str__(self)}\
                targetFolderPath: {self.targetFolderPath}\n\
                targetFolderName: {self.targetFolderName}\n\
                targetFolderSize: {self.targetFolderSize}\n\
                targetFolderFileCount: {self.targetFolderFileCount}\n\
                targetStockageTotalMemory: {self.targetStockageTotalMemory}\n\
                targetStockageAvailableMemory: {self.targetStockageAvailableMemory}\n\
                targetStockageUsagePercentage: {self.targetStockageUsagePercentage}\n")
        else:
            return NOT_CONFORM_TEXT
