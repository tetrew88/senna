"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveResetted import *
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveUpdated import *

"""basic values"""
BASIC_DESCRIPTION = "instance of ram time to live resetted event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a ram time to live resetted event"

class RamTimeToLiveResetted(SystemStockageTimeToLiveResetted, RamTimeToLiveUpdated):
    """
        class contained all basic information/functionality of a ram time to live resetted event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassLifeCycleEvent
                SystemComponentEvent
                SystemComponentLifeCycleEvent
                SystemComponentTimeToLiveUpdated
                SystemComponentTimeToLiveResetted
                FolderEvent
                FolderLifeCycleEvent
                FolderTimeToLiveUpdated
                FolderTimeToLiveResetted
                SystemStockageEvent
                SystemStockageLifeCycleEvent
                SystemStockageTimeToLiveUpdated
                SystemStockageTimeToLiveResetted
                RamEvent
                RamLifeCycleEvent
                RamTimeToLiveUpdated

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

                oldTimeToLive: int
                newTimeToLive: int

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
                    targetId: id of the target ram whose TTL was resetted (int)
                    targetClassUuid: uuid of the ram whose TTL was resetted (str)
                    targetClassName: class name of the ram whose TTL was resetted (str)
                    targetClassId: class id of the ram whose TTL was resetted (int)
                    targetClassCode: class code of the ram whose TTL was resetted (int)
                    oldTimeToLive: previous timeToLive value of the target instance (int)
                    newTimeToLive: renewed timeToLive value of the target instance (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: RamTimeToLiveResetted)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: RamTimeToLiveResetted)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: RamTimeToLiveResetted)

                set methods:
                    set_target_from_component: method used for set target class and ram information including timeToLive from a Ram instance, refuse other instance (return: bool)
    """

    def __init__(self, oldTimeToLive: int = 0, newTimeToLive: int = 0, targetFolderPath: str = "", targetFolderName: str = "", targetFolderSize: int = -1, targetFolderFileCount: int = -1, targetStockageTotalMemory: int = -1, targetStockageAvailableMemory: int = -1, targetStockageUsagePercentage: float = -1.0, targetComponentName: str = "", targetComponentType: str = "", targetSystemId: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "ramLifeCycleEvent", event: str = "ram time to live resetted", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "RamTimeToLiveResetted", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "RamTimeToLiveResetted", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemStockageTimeToLiveResetted.__init__(self,
                                                      oldTimeToLive=oldTimeToLive,
                                                      newTimeToLive=newTimeToLive,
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

    ###methods###
    """set methods"""
    def set_target_from_component(self, targetComponent: Ram):
        """
            method used for set target class and ram information including timeToLive from a Ram instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetComponent, Ram):
                if SystemStockageTimeToLiveResetted.set_target_from_component(self, targetComponent):
                    success = True

        return success
