"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageEqualityChecked import *
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramComparisonEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of ram equality checked event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a ram equality checked event"

class RamEqualityChecked(SystemStockageEqualityChecked, RamComparisonEvent):
    """
        class contained all basic information/functinality of a ram equality checked event:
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
                SystemStockageEqualityChecked
                RamEvent
                RamComparisonEvent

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

                comparedId: int
                comparedClassUuid: str
                comparedClassName: str
                comparedClassId: int
                comparedClassCode: int

                isEqual: bool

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
                    targetId: id of the primary target ram compared (int)
                    targetClassUuid: uuid of the primary target ram compared (str)
                    targetClassName: class name of the primary target ram compared (str)
                    targetClassId: class id of the primary target ram compared (int)
                    targetClassCode: class code of the primary target ram compared (int)

                target system component information:
                    targetComponentName: componentName of the target ram (str)
                    targetComponentType: componentType of the target ram (str)
                    targetSystemId: systemId of the target ram (int)

                target folder information:
                    targetFolderPath: folderPath of the target ram (str)
                    targetFolderName: folderName of the target ram (str)
                    targetFolderSize: folderSize of the target ram (-1: content not analyzed) (int)
                    targetFolderFileCount: folderFileCount of the target ram (-1: content not analyzed) (int)

                target ram information:
                    targetStockageTotalMemory: stockageTotalMemory of the target ram, in bytes (-1: unknown) (int)
                    targetStockageAvailableMemory: stockageAvailableMemory of the target ram, in bytes (-1: unknown) (int)
                    targetStockageUsagePercentage: stockageUsagePercentage of the target ram (-1.0: unknown) (float)

                compared information:
                    comparedId: id of the second ram compared (int)
                    comparedClassUuid: uuid of the second ram compared (str)
                    comparedClassName: class name of the second ram compared (str)
                    comparedClassId: class id of the second ram compared (int)
                    comparedClassCode: class code of the second ram compared (int)

                equality information:
                    isEqual: allow to know if both instances were equal (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: RamEqualityChecked)
                    __init_from_json__: method used for initialize the class from json value (return: RamEqualityChecked)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: RamEqualityChecked)

                compare methods:
                    check_equality: method used for check equality between two Ram instances and populate data (return: bool)
    """

    def __init__(self, isEqual: bool = True, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetFolderPath: str = "", targetFolderName: str = "", targetFolderSize: int = -1, targetFolderFileCount: int = -1, targetStockageTotalMemory: int = -1, targetStockageAvailableMemory: int = -1, targetStockageUsagePercentage: float = -1.0, targetComponentName: str = "", targetComponentType: str = "", targetSystemId: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "ramComparisonEvent", event: str = "ram equality checked", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "RamEqualityChecked", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "RamEqualityChecked", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemStockageEqualityChecked.__init__(self,
                                                   isEqual=isEqual,
                                                   comparedId=comparedId,
                                                   comparedClassUuid=comparedClassUuid,
                                                   comparedClassName=comparedClassName,
                                                   comparedClassId=comparedClassId,
                                                   comparedClassCode=comparedClassCode,
                                                   targetFolderPath=targetFolderPath,
                                                   targetFolderName=targetFolderName,
                                                   targetFolderSize=targetFolderSize,
                                                   targetFolderFileCount=targetFolderFileCount,
                                                   targetStockageTotalMemory=targetStockageTotalMemory,
                                                   targetStockageAvailableMemory=targetStockageAvailableMemory,
                                                   targetStockageUsagePercentage=targetStockageUsagePercentage,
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
        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    RamEqualityChecked
        """
        self = False

        try:
            if RamEqualityChecked.check_attribute_type_conformity(data, dict):
                try:
                    self = RamEqualityChecked(
                        id=data["id"],
                        isEqual=data["isEqual"],
                        comparedId=data["comparedId"],
                        comparedClassUuid=data["comparedClassUuid"],
                        comparedClassName=data["comparedClassName"],
                        comparedClassId=data["comparedClassId"],
                        comparedClassCode=data["comparedClassCode"],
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
                    RamEqualityChecked
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = RamEqualityChecked.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    RamEqualityChecked
        """
        self = dictData = False

        try:
            if RamEqualityChecked.check_attribute_type_conformity(data, bytes):
                self = RamEqualityChecked.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###methods###
    """compare methods"""
    def check_equality(self, primaryInstance: Ram, comparedInstance: Ram):
        """
            method used for check equality between two Ram instances and populate data

                return:
                    bool
        """
        success = False

        if isinstance(primaryInstance, Ram) and isinstance(comparedInstance, Ram):
            if SystemStockageEqualityChecked.check_equality(self, primaryInstance, comparedInstance):
                success = True

        return success
