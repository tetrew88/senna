"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.incompatibleProcessMonitorComparison import *
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.applicationMonitorComparisonError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of incompatible application monitor comparison error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an incompatible application monitor comparison error"

class IncompatibleApplicationMonitorComparison(IncompatibleProcessMonitorComparison, ApplicationMonitorComparisonError):
    """
        class contained all basic information/functionality of an incompatible application monitor comparison error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassComparisonEvent
                ClassComparisonError
                MonitorEvent
                MonitorError
                MonitorComparisonError
                IncompatibleMonitorComparison
                ProcessMonitorEvent
                ProcessMonitorError
                ProcessMonitorComparisonError
                IncompatibleProcessMonitorComparison
                ApplicationMonitorEvent
                ApplicationMonitorError
                ApplicationMonitorComparisonError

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

                targetMonitorName: str
                targetMonitorInterval: float
                targetMonitorIsRunning: bool

                targetMonitorProcessCount: int
                targetMonitorRunningProcessCount: int

                comparedId: int
                comparedClassUuid: str
                comparedClassName: str
                comparedClassId: int
                comparedClassCode: int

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
                    targetId: id of the primary target application monitor involved in the incompatible comparison (int)
                    targetClassUuid: uuid of the primary target application monitor (str)
                    targetClassName: class name of the primary target application monitor (str)
                    targetClassId: class id of the primary target application monitor (int)
                    targetClassCode: class code of the primary target application monitor (int)

                target monitor information:
                    targetMonitorName: monitorName of the target application monitor (str)
                    targetMonitorInterval: monitorInterval of the target application monitor, in seconds (float)
                    targetMonitorIsRunning: monitorIsRunning of the target application monitor (bool)

                target application monitor information:
                    targetMonitorProcessCount: monitorProcessCount of the target application monitor: number of watched programs (int)
                    targetMonitorRunningProcessCount: monitorRunningProcessCount of the target application monitor: number of watched programs in progress (int)

                compared information:
                    comparedId: id of the secondary compared application monitor (int)
                    comparedClassUuid: uuid of the secondary compared application monitor (str)
                    comparedClassName: class name of the secondary compared application monitor (str)
                    comparedClassId: class id of the secondary compared application monitor (int)
                    comparedClassCode: class code of the secondary compared application monitor (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: IncompatibleApplicationMonitorComparison)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: IncompatibleApplicationMonitorComparison)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: IncompatibleApplicationMonitorComparison)
    """

    def __init__(self, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetMonitorProcessCount: int = 0, targetMonitorRunningProcessCount: int = 0, targetMonitorName: str = "", targetMonitorInterval: float = 0.0, targetMonitorIsRunning: bool = False, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "applicationMonitorComparisonError", event: str = "incompatible application monitor comparison", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_NOT_CONFORM, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "IncompatibleApplicationMonitorComparison", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "IncompatibleApplicationMonitorComparison", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            IncompatibleProcessMonitorComparison.__init__(self,
                                                          comparedId=comparedId,
                                                          comparedClassUuid=comparedClassUuid,
                                                          comparedClassName=comparedClassName,
                                                          comparedClassId=comparedClassId,
                                                          comparedClassCode=comparedClassCode,
                                                          targetMonitorProcessCount=targetMonitorProcessCount,
                                                          targetMonitorRunningProcessCount=targetMonitorRunningProcessCount,
                                                          targetMonitorName=targetMonitorName,
                                                          targetMonitorInterval=targetMonitorInterval,
                                                          targetMonitorIsRunning=targetMonitorIsRunning,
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
