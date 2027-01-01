"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.toolEvents.toolEvent import *
from classes.tools.measureHistoryTools.measureHistoryTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of measure history tool event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all measure history tool event of the core"

class MeasureHistoryToolEvent(ToolEvent):
    """
        class contained all basic information/functionality of all measure history tool event of the core:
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

                measureHistoryValue: str
                measureHistoryOperation: str
                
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
                    eventCode: code of the event, see the error code values of globalValues (int (0: no code))
                    eventLevel: level of the event (int (0: default, 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed, see treat and untreat (bool)

                target information:
                    targetId: id of the target measure history tool who raised the event (int)
                    targetClassUuid: uuid of the measure history tool who raised the event (str)
                    targetClassName: class name of the measure history tool who raised the event (str)
                    targetClassId: class id of the measure history tool who raised the event (int)
                    targetClassCode: class code of the measure history tool who raised the event (int)

                target tool information:
                    targetToolId: toolId of the target measure history tool (int)
                    targetToolType: toolType of the target measure history tool (str)
                    targetToolName: toolName of the target measure history tool (str)
                    targetToolVersion: toolVersion of the target measure history tool (str)

                measure history information:
                    measureHistoryValue: text concerned by the operation: hour, interval or cron text (str, example: "0 22 * * *")
                    measureHistoryOperation: measure history operation performed (str: create, save, build, search)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MeasureHistoryToolEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MeasureHistoryToolEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MeasureHistoryToolEvent)

                check methods:
                    check_measureHistoryValue_conformity: method used for check the conformity of the measureHistoryValue attribute (return: bool)
                    check_measureHistoryOperation_conformity: method used for check the conformity of the measureHistoryOperation attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_tool: method used for set target class and tool information from a MeasureHistoryTool instance, refuse other instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, measureHistoryValue: str = "", measureHistoryOperation: str = "", targetToolId: int = 0, targetToolType: str = "", targetToolName: str = "", targetToolVersion: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "measureHistoryToolEvent", event: str = "measure history tool event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "MeasureHistoryToolEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MeasureHistoryToolEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(measureHistoryValue, str):
                if self.check_attribute_type_conformity(measureHistoryOperation, str):
                    self._measureHistoryValue = measureHistoryValue
                    self._measureHistoryOperation = measureHistoryOperation
                else:
                    raise TypeError("measureHistoryOperation must be str")
            else:
                raise TypeError("measureHistoryValue must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def measureHistoryValue(self):
        return self._measureHistoryValue

    @measureHistoryValue.setter
    def measureHistoryValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._measureHistoryValue = value
                self.update_update_informations()
            else:
                raise TypeError("measureHistoryValue must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def measureHistoryOperation(self):
        return self._measureHistoryOperation

    @measureHistoryOperation.setter
    def measureHistoryOperation(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._measureHistoryOperation = value
                self.update_update_informations()
            else:
                raise TypeError("measureHistoryOperation must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_measureHistoryValue_conformity(self):
        """
            method used for check the measureHistoryValue attribute conformity

                return:
                    bool
        """
        measureHistoryValueIsConform = False

        if self.check_attribute_type_conformity(self.measureHistoryValue, str):
            measureHistoryValueIsConform = True

        return measureHistoryValueIsConform

    def check_measureHistoryOperation_conformity(self):
        """
            method used for check the measureHistoryOperation attribute conformity

                return:
                    bool
        """
        measureHistoryOperationIsConform = False

        if self.check_attribute_type_conformity(self.measureHistoryOperation, str):
            measureHistoryOperationIsConform = True

        return measureHistoryOperationIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ToolEvent.check_attributes_conformity(self):
            if self.check_measureHistoryValue_conformity() and self.check_measureHistoryOperation_conformity():
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_tool(self, targetTool: MeasureHistoryTool):
        """
            method used for set target class and tool information from a MeasureHistoryTool instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetTool, MeasureHistoryTool):
                if ToolEvent.set_target_from_tool(self, targetTool):
                    success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "measureHistoryValue":
                        self.measureHistoryValue = updateData[key]
                        success = True

                    elif key == "measureHistoryOperation":
                        self.measureHistoryOperation = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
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
                    'measureHistoryValue': self.measureHistoryValue,
                    'measureHistoryOperation': self.measureHistoryOperation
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
                    self.measureHistoryValue = data['measureHistoryValue']
                    self.measureHistoryOperation = data['measureHistoryOperation']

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
                measureHistoryValue: {self.measureHistoryValue}\n\
                measureHistoryOperation: {self.measureHistoryOperation}\n")
        else:
            return NOT_CONFORM_TEXT