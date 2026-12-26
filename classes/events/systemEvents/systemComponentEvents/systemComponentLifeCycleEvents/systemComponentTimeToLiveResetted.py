"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveUpdated import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system component time to live resetted event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a system component time to live resetted event"

class SystemComponentTimeToLiveResetted(SystemComponentTimeToLiveUpdated):
    """
        class contained all basic information/functinality of a system component time to live resetted event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassLifeCycleEvent
                SystemComponentEvent
                SystemComponentLifeCycleEvent
                SystemComponentTimeToLiveUpdated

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

                oldTimeToLive: int
                newTimeToLive: int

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
                    targetId: id of the target system component whose TTL was resetted (int)
                    targetClassUuid: uuid of the system component whose TTL was resetted (str)
                    targetClassName: class name of the system component whose TTL was resetted (str)
                    targetClassId: class id of the system component whose TTL was resetted (int)
                    targetClassCode: class code of the system component whose TTL was resetted (int)
                    oldTimeToLive: previous timeToLive value of the target instance (int)
                    newTimeToLive: renewed timeToLive value of the target instance (int)

                target system component information:
                    targetComponentName: componentName of the target system component (str)
                    targetComponentType: componentType of the target system component (str)
                    targetSystemId: systemId of the target system component (int)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: SystemComponentTimeToLiveResetted)
                    __init_from_json__: method used for initialize the class from json value (return: SystemComponentTimeToLiveResetted)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: SystemComponentTimeToLiveResetted)

                set methods:
                    set_target_from_component: method used for set target class and system component information including timeToLive from a SystemComponent instance (return: bool)
    """

    def __init__(self, oldTimeToLive: int = 0, newTimeToLive: int = 0, targetComponentName: str = "", targetComponentType: str = "", targetSystemId: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "systemComponentLifeCycleEvent", event: str = "system component time to live resetted", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "SystemComponentTimeToLiveResetted", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemComponentTimeToLiveResetted", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemComponentTimeToLiveUpdated.__init__(self,
                                                      oldTimeToLive=oldTimeToLive,
                                                      newTimeToLive=newTimeToLive,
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
                    SystemComponentTimeToLiveResetted
        """
        self = False

        try:
            if SystemComponentTimeToLiveResetted.check_attribute_type_conformity(data, dict):
                try:
                    self = SystemComponentTimeToLiveResetted(
                        id=data["id"],
                        oldTimeToLive=data["oldTimeToLive"],
                        newTimeToLive=data["newTimeToLive"],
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
                    SystemComponentTimeToLiveResetted
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = SystemComponentTimeToLiveResetted.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    SystemComponentTimeToLiveResetted
        """
        self = dictData = False

        try:
            if SystemComponentTimeToLiveResetted.check_attribute_type_conformity(data, bytes):
                self = SystemComponentTimeToLiveResetted.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###methods###
    """set methods"""
    def set_target_from_component(self, targetComponent: SystemComponent):
        """
            method used for set target class and system component information including timeToLive from a SystemComponent instance

                return:
                    bool
        """
        success = False

        if SystemComponentTimeToLiveUpdated.set_target_from_component(self, targetComponent):
            self.oldTimeToLive = targetComponent.timeToLive
            self.newTimeToLive = targetComponent.timeToLive
            success = True

        return success
