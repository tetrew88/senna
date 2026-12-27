"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of tool event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all tool event of the core"

class ToolEvent(ClassEvent):
    """
        class contained all basic information/functionality of all tool event of the core:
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

                targetToolId: int
                targetToolType: str
                targetToolName: str
                targetToolVersion: str
                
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
                    targetId: id of the target tool instance (int)
                    targetClassUuid: uuid of the target tool instance (str)
                    targetClassName: class name of the target tool instance (str)
                    targetClassId: class id of the target tool instance (int)
                    targetClassCode: class code of the target tool instance (int)

                target tool information:
                    targetToolId: toolId of the target tool (int)
                    targetToolType: toolType of the target tool (str)
                    targetToolName: toolName of the target tool (str)
                    targetToolVersion: toolVersion of the target tool (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ToolEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ToolEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ToolEvent)

                check methods:
                    check_targetToolId_conformity: method used for check the conformity of the targetToolId attribute (return: bool)
                    check_targetToolType_conformity: method used for check the conformity of the targetToolType attribute (return: bool)
                    check_targetToolName_conformity: method used for check the conformity of the targetToolName attribute (return: bool)
                    check_targetToolVersion_conformity: method used for check the conformity of the targetToolVersion attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and tool information from a Tool instance, refuse other instance (return: bool)
                    set_target_from_tool: method used for set target class and tool information from a Tool instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetToolId: int = 0, targetToolType: str = "", targetToolName: str = "", targetToolVersion: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "toolEvent", event: str = "tool event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ToolEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ToolEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetToolId, int):
                if self.check_attribute_type_conformity(targetToolType, str):
                    if self.check_attribute_type_conformity(targetToolName, str):
                        if self.check_attribute_type_conformity(targetToolVersion, str):
                            self._targetToolId = targetToolId
                            self._targetToolType = targetToolType
                            self._targetToolName = targetToolName
                            self._targetToolVersion = targetToolVersion
                        else:
                            raise TypeError("targetToolVersion must be str")
                    else:
                        raise TypeError("targetToolName must be str")
                else:
                    raise TypeError("targetToolType must be str")
            else:
                raise TypeError("targetToolId must be int")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetToolId(self):
        return self._targetToolId

    @targetToolId.setter
    def targetToolId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetToolId = value
                self.update_update_informations()
            else:
                raise TypeError("targetToolId must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetToolType(self):
        return self._targetToolType

    @targetToolType.setter
    def targetToolType(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetToolType = value
                self.update_update_informations()
            else:
                raise TypeError("targetToolType must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetToolName(self):
        return self._targetToolName

    @targetToolName.setter
    def targetToolName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetToolName = value
                self.update_update_informations()
            else:
                raise TypeError("targetToolName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetToolVersion(self):
        return self._targetToolVersion

    @targetToolVersion.setter
    def targetToolVersion(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetToolVersion = value
                self.update_update_informations()
            else:
                raise TypeError("targetToolVersion must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetToolId_conformity(self):
        """
            method used for check the targetToolId attribute conformity

                return:
                    bool
        """
        targetToolIdIsConform = False

        if self.check_attribute_type_conformity(self.targetToolId, int):
            targetToolIdIsConform = True

        return targetToolIdIsConform

    def check_targetToolType_conformity(self):
        """
            method used for check the targetToolType attribute conformity

                return:
                    bool
        """
        targetToolTypeIsConform = False

        if self.check_attribute_type_conformity(self.targetToolType, str):
            targetToolTypeIsConform = True

        return targetToolTypeIsConform

    def check_targetToolName_conformity(self):
        """
            method used for check the targetToolName attribute conformity

                return:
                    bool
        """
        targetToolNameIsConform = False

        if self.check_attribute_type_conformity(self.targetToolName, str):
            targetToolNameIsConform = True

        return targetToolNameIsConform

    def check_targetToolVersion_conformity(self):
        """
            method used for check the targetToolVersion attribute conformity

                return:
                    bool
        """
        targetToolVersionIsConform = False

        if self.check_attribute_type_conformity(self.targetToolVersion, str):
            targetToolVersionIsConform = True

        return targetToolVersionIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetToolId_conformity() and self.check_targetToolType_conformity()
                    and self.check_targetToolName_conformity() and self.check_targetToolVersion_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: Tool):
        """
            method used for set target class and tool information from a Tool instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Tool):
                if self.set_target_from_tool(instance):
                    success = True

        return success

    def set_target_from_tool(self, targetTool: Tool):
        """
            method used for set target class and tool information from a Tool instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetTool, Tool):
                if targetTool.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetTool):
                        self.targetToolId = targetTool.toolId
                        self.targetToolType = targetTool.toolType
                        self.targetToolName = targetTool.toolName
                        self.targetToolVersion = targetTool.toolVersion
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetToolId":
                        self.targetToolId = updateData[key]
                        success = True

                    elif key == "targetToolType":
                        self.targetToolType = updateData[key]
                        success = True

                    elif key == "targetToolName":
                        self.targetToolName = updateData[key]
                        success = True

                    elif key == "targetToolVersion":
                        self.targetToolVersion = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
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
                    'targetToolId': self.targetToolId,
                    'targetToolType': self.targetToolType,
                    'targetToolName': self.targetToolName,
                    'targetToolVersion': self.targetToolVersion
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
                    self.targetToolId = data['targetToolId']
                    self.targetToolType = data['targetToolType']
                    self.targetToolName = data['targetToolName']
                    self.targetToolVersion = data['targetToolVersion']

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
                targetToolId: {self.targetToolId}\n\
                targetToolType: {self.targetToolType}\n\
                targetToolName: {self.targetToolName}\n\
                targetToolVersion: {self.targetToolVersion}\n")
        else:
            return NOT_CONFORM_TEXT