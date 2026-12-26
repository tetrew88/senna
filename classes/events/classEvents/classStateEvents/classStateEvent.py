"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of class state event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a class state event"

class ClassStateEvent(ClassEvent):
    """
        class contained all basic information/functinality of a class state event:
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

                stateName: str
                oldState: str
                newState: str
                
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
                    targetId: id of the target element whose state changed (int)
                    targetClassUuid: uuid of the element whose state changed (str)
                    targetClassName: name of the class whose state changed (str)
                    targetClassId: id of the class whose state changed (int)
                    targetClassCode: code of the class whose state changed (int)

                state transition information:
                    stateName: name of the state that changed (str)
                    oldState: previous state value (str)
                    newState: new state value (str)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: ClassStateEvent)
                    __init_from_json__: method used for initialize the class from json value (return: ClassStateEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: ClassStateEvent)

                check methods:
                    check_stateName_conformity: method used for check the conformity of the stateName attribute (return: bool)
                    check_oldState_conformity: method used for check the conformity of the oldState attribute (return: bool)
                    check_newState_conformity: method used for check the conformity of the newState attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, stateName: str = "", oldState: str = "", newState: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "classStateEvent", event: str = "class state event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ClassStateEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ClassStateEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(stateName, str):
                if self.check_attribute_type_conformity(oldState, str):
                    if self.check_attribute_type_conformity(newState, str):
                        self._stateName = stateName
                        self._oldState = oldState
                        self._newState = newState
                    else:
                        raise TypeError("newState must be str")
                else:
                    raise TypeError("oldState must be str")
            else:
                raise TypeError("stateName must be str")

        except Exception as error:
            raise error


    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    ClassStateEvent
        """
        self = False

        try:
            if ClassStateEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = ClassStateEvent(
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
        """
            method used for init the class from a json value

                return:
                    ClassStateEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = ClassStateEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    ClassStateEvent
        """
        self = dictData = False

        try:
            if ClassStateEvent.check_attribute_type_conformity(data, bytes):
                self = ClassStateEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self


    ###Properties###
    @property
    def stateName(self):
        return self._stateName

    @stateName.setter
    def stateName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._stateName = value
                self.update_update_informations()
            else:
                raise TypeError("stateName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def oldState(self):
        return self._oldState

    @oldState.setter
    def oldState(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._oldState = value
                self.update_update_informations()
            else:
                raise TypeError("oldState must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def newState(self):
        return self._newState

    @newState.setter
    def newState(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._newState = value
                self.update_update_informations()
            else:
                raise TypeError("newState must be str")
        else:
            raise PermissionError("readOnly class")


    ###methods###
    """check methods"""
    def check_stateName_conformity(self):
        stateNameIsConform = False

        if self.check_attribute_type_conformity(self.stateName, str):
            stateNameIsConform = True

        return stateNameIsConform

    def check_oldState_conformity(self):
        oldStateIsConform = False

        if self.check_attribute_type_conformity(self.oldState, str):
            oldStateIsConform = True

        return oldStateIsConform

    def check_newState_conformity(self):
        newStateIsConform = False

        if self.check_attribute_type_conformity(self.newState, str):
            newStateIsConform = True

        return newStateIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_stateName_conformity() and self.check_oldState_conformity()
                    and self.check_newState_conformity()):
                attributesAreConform = True

        return attributesAreConform


    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "stateName":
                        self.stateName = updateData[key]
                        success = True

                    elif key == "oldState":
                        self.oldState = updateData[key]
                        success = True

                    elif key == "newState":
                        self.newState = updateData[key]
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
                    'stateName': self.stateName,
                    'oldState': self.oldState,
                    'newState': self.newState
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.stateName = data['stateName']
                    self.oldState = data['oldState']
                    self.newState = data['newState']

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
                stateName: {self.stateName}\n\
                oldState: {self.oldState}\n\
                newState: {self.newState}\n")
        else:
            return NOT_CONFORM_TEXT