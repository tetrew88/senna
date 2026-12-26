"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolLifeCycleEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of tool cloned event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a tool cloned event"

class ToolCloned(ToolLifeCycleEvent):
    """
        class contained all basic information/functinality of a tool cloned event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassLifeCycleEvent
                ToolEvent
                ToolLifeCycleEvent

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

                targetToolId: int
                targetToolType: str
                targetToolName: str
                targetToolVersion: str

                cloneId: int
                cloneUuid: str
                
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
                    targetId: id of the target tool who was cloned (int)
                    targetClassUuid: uuid of the tool who was cloned (str)
                    targetClassName: class name of the tool who was cloned (str)
                    targetClassId: class id of the tool who was cloned (int)
                    targetClassCode: class code of the tool who was cloned (int)

                target tool information:
                    targetToolId: toolId of the target tool (int)
                    targetToolType: toolType of the target tool (str)
                    targetToolName: toolName of the target tool (str)
                    targetToolVersion: toolVersion of the target tool (str)

                clone information:
                    cloneId: id of the newly created clone instance (int)
                    cloneUuid: uuid of the newly created clone instance (str)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: ToolCloned)
                    __init_from_json__: method used for initialize the class from json value (return: ToolCloned)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: ToolCloned)

                check methods:
                    check_cloneId_conformity: method used for check the conformity of the cloneId attribute (return: bool)
                    check_cloneUuid_conformity: method used for check the conformity of the cloneUuid attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_clone_from_instance: method used for set clone information from a Tool instance (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, cloneId: int = 0, cloneUuid: str = "", targetToolId: int = 0, targetToolType: str = "", targetToolName: str = "", targetToolVersion: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "toolLifeCycleEvent", event: str = "tool cloned", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ToolCloned", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ToolCloned", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ToolLifeCycleEvent.__init__(self,
                                        targetToolId=targetToolId,
                                        targetToolType=targetToolType,
                                        targetToolName=targetToolName,
                                        targetToolVersion=targetToolVersion,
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

            if self.check_attribute_type_conformity(cloneId, int):
                if self.check_attribute_type_conformity(cloneUuid, str):
                    self._cloneId = cloneId
                    self._cloneUuid = cloneUuid
                else:
                    raise TypeError("cloneUuid must be str")
            else:
                raise TypeError("cloneId must be int")

        except Exception as error:
            raise error


    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    ToolCloned
        """
        self = False

        try:
            if ToolCloned.check_attribute_type_conformity(data, dict):
                try:
                    self = ToolCloned(
                        id=data["id"],
                        cloneId=data["cloneId"],
                        cloneUuid=data["cloneUuid"],
                        targetToolId=data["targetToolId"],
                        targetToolType=data["targetToolType"],
                        targetToolName=data["targetToolName"],
                        targetToolVersion=data["targetToolVersion"],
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
                    ToolCloned
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = ToolCloned.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    ToolCloned
        """
        self = dictData = False

        try:
            if ToolCloned.check_attribute_type_conformity(data, bytes):
                self = ToolCloned.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self


    ###Properties###
    @property
    def cloneId(self):
        return self._cloneId

    @cloneId.setter
    def cloneId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._cloneId = value
                self.update_update_informations()
            else:
                raise TypeError("cloneId must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def cloneUuid(self):
        return self._cloneUuid

    @cloneUuid.setter
    def cloneUuid(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._cloneUuid = value
                self.update_update_informations()
            else:
                raise TypeError("cloneUuid must be str")
        else:
            raise PermissionError("readOnly class")


    ###methods###
    """check methods"""
    def check_cloneId_conformity(self):
        cloneIdIsConform = False

        if self.check_attribute_type_conformity(self.cloneId, int):
            cloneIdIsConform = True

        return cloneIdIsConform

    def check_cloneUuid_conformity(self):
        cloneUuidIsConform = False

        if self.check_attribute_type_conformity(self.cloneUuid, str):
            cloneUuidIsConform = True

        return cloneUuidIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ToolLifeCycleEvent.check_attributes_conformity(self):
            if self.check_cloneId_conformity() and self.check_cloneUuid_conformity():
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_clone_from_instance(self, instance: Tool):
        """
            method used for set clone information from a Tool instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Tool):
                if instance.check_conformity():
                    self.cloneId = instance.id
                    self.cloneUuid = instance.uuid
                    success = True

        return success


    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "cloneId":
                        self.cloneId = updateData[key]
                        success = True

                    elif key == "cloneUuid":
                        self.cloneUuid = updateData[key]
                        success = True

                    else:
                        pass

                if ToolLifeCycleEvent.update(self, updateData):
                    success = True

        return success


    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ToolLifeCycleEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'cloneId': self.cloneId,
                    'cloneUuid': self.cloneUuid
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.cloneId = data['cloneId']
                    self.cloneUuid = data['cloneUuid']

                    if ToolLifeCycleEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False


                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ToolLifeCycleEvent.__str__(self)}\
                cloneId: {self.cloneId}\n\
                cloneUuid: {self.cloneUuid}\n")
        else:
            return NOT_CONFORM_TEXT