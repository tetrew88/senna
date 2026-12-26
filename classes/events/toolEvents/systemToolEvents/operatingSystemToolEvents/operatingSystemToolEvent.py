"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.toolEvents.toolEvent import *
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of operating system tool event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all operating system tool event of the core"

class OperatingSystemToolEvent(ToolEvent):
    """
        class contained all basic information/functinality of all operating system tool event of the core:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ToolEvent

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

                operatingSystemValue: str
                operatingSystemAction: str
                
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
                    targetId: id of the target operating system tool who raised the event (int)
                    targetClassUuid: uuid of the operating system tool who raised the event (str)
                    targetClassName: class name of the operating system tool who raised the event (str)
                    targetClassId: class id of the operating system tool who raised the event (int)
                    targetClassCode: class code of the operating system tool who raised the event (int)

                target tool information:
                    targetToolId: toolId of the target operating system tool (int)
                    targetToolType: toolType of the target operating system tool (str)
                    targetToolName: toolName of the target operating system tool (str)
                    targetToolVersion: toolVersion of the target operating system tool (str)

                operating system information:
                    operatingSystemValue: value concerned by the operation, in text: name, release, version... (str)
                    operatingSystemAction: operation performed (str: read, compare)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: OperatingSystemToolEvent)
                    __init_from_json__: method used for initialize the class from json value (return: OperatingSystemToolEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: OperatingSystemToolEvent)

                check methods:
                    check_operatingSystemValue_conformity: method used for check the conformity of the operatingSystemValue attribute (return: bool)
                    check_operatingSystemAction_conformity: method used for check the conformity of the operatingSystemAction attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_tool: method used for set target class and tool information from an OperatingSystemTool instance, refuse other instance (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, operatingSystemValue: str = "", operatingSystemAction: str = "", targetToolId: int = 0, targetToolType: str = "", targetToolName: str = "", targetToolVersion: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "operatingSystemToolEvent", event: str = "operating system tool event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "OperatingSystemToolEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "OperatingSystemToolEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ToolEvent.__init__(self,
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

            if self.check_attribute_type_conformity(operatingSystemValue, str):
                if self.check_attribute_type_conformity(operatingSystemAction, str):
                    self._operatingSystemValue = operatingSystemValue
                    self._operatingSystemAction = operatingSystemAction
                else:
                    raise TypeError("operatingSystemAction must be str")
            else:
                raise TypeError("operatingSystemValue must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    OperatingSystemToolEvent
        """
        self = False

        try:
            if OperatingSystemToolEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = OperatingSystemToolEvent(
                        id=data["id"],
                        operatingSystemValue=data["operatingSystemValue"],
                        operatingSystemAction=data["operatingSystemAction"],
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
                    OperatingSystemToolEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = OperatingSystemToolEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    OperatingSystemToolEvent
        """
        self = dictData = False

        try:
            if OperatingSystemToolEvent.check_attribute_type_conformity(data, bytes):
                self = OperatingSystemToolEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def operatingSystemValue(self):
        return self._operatingSystemValue

    @operatingSystemValue.setter
    def operatingSystemValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._operatingSystemValue = value
                self.update_update_informations()
            else:
                raise TypeError("operatingSystemValue must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def operatingSystemAction(self):
        return self._operatingSystemAction

    @operatingSystemAction.setter
    def operatingSystemAction(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._operatingSystemAction = value
                self.update_update_informations()
            else:
                raise TypeError("operatingSystemAction must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_operatingSystemValue_conformity(self):
        operatingSystemValueIsConform = False

        if self.check_attribute_type_conformity(self.operatingSystemValue, str):
            operatingSystemValueIsConform = True

        return operatingSystemValueIsConform

    def check_operatingSystemAction_conformity(self):
        operatingSystemActionIsConform = False

        if self.check_attribute_type_conformity(self.operatingSystemAction, str):
            operatingSystemActionIsConform = True

        return operatingSystemActionIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ToolEvent.check_attributes_conformity(self):
            if self.check_operatingSystemValue_conformity() and self.check_operatingSystemAction_conformity():
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_tool(self, targetTool: OperatingSystemTool):
        """
            method used for set target class and tool information from an OperatingSystemTool instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetTool, OperatingSystemTool):
                if ToolEvent.set_target_from_tool(self, targetTool):
                    success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "operatingSystemValue":
                        self.operatingSystemValue = updateData[key]
                        success = True

                    elif key == "operatingSystemAction":
                        self.operatingSystemAction = updateData[key]
                        success = True

                    else:
                        pass

                if ToolEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ToolEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'operatingSystemValue': self.operatingSystemValue,
                    'operatingSystemAction': self.operatingSystemAction
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.operatingSystemValue = data['operatingSystemValue']
                    self.operatingSystemAction = data['operatingSystemAction']

                    if ToolEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False


                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ToolEvent.__str__(self)}\
                operatingSystemValue: {self.operatingSystemValue}\n\
                operatingSystemAction: {self.operatingSystemAction}\n")
        else:
            return NOT_CONFORM_TEXT
