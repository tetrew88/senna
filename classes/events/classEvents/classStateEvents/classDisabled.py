"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateChanged import *

"""basic values"""
BASIC_DESCRIPTION = "instance of class disabled event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a class disabled event"

class ClassDisabled(ClassStateChanged):
    """
        class contained all basic information/functinality of a class disabled event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassStateEvent
                ClassStateChanged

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

                stateName: str
                oldState: str
                newState: str

            methods:
                __init__: init of the class

                static methods:
                    check_attribute_type_conformity: method used for check the conformity of an attribute (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict (return: ClassDisabled)
                    __init_from_json__: method used for initialize the class from json value (return: ClassDisabled)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: ClassDisabled)
    """

    def __init__(self, stateName: str = "isActive", oldState: str = "True", newState: str = "False", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "classStateEvent", event: str = "class disabled", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ClassDisabled", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ClassDisabled", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ClassStateChanged.__init__(self,
                                       stateName=stateName,
                                       oldState=oldState,
                                       newState=newState,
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
        self = False

        try:
            if ClassDisabled.check_attribute_type_conformity(data, dict):
                try:
                    self = ClassDisabled(
                        id=data["id"],
                        stateName=data["stateName"],
                        oldState=data["oldState"],
                        newState=data["newState"],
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
        self = dictData = False

        try:
            dictData = json.loads(data)
            self = ClassDisabled.__init_from_dict__(dictData)
        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        self = dictData = False

        try:
            if ClassDisabled.check_attribute_type_conformity(data, bytes):
                self = ClassDisabled.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")
        except Exception as error:
            raise error

        return self