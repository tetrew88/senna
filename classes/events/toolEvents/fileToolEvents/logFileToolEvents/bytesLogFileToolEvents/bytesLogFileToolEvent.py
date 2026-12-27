"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.toolEvents.fileToolEvents.bytesFileToolEvents.bytesFileToolEvent import *
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.logFileToolEvent import *
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of bytes log file tool event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all bytes log file tool event of the core"

class BytesLogFileToolEvent(BytesFileToolEvent, LogFileToolEvent):
    """
        class contained all basic information/functinality of all bytes log file tool event of the core:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ToolEvent
                FileToolEvent
                BytesFileToolEvent
                LogFileToolEvent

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

                filePath: str
                fileAction: str
                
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
                    targetId: id of the target bytes log file tool who raised the event (int)
                    targetClassUuid: uuid of the bytes log file tool who raised the event (str)
                    targetClassName: class name of the bytes log file tool who raised the event (str)
                    targetClassId: class id of the bytes log file tool who raised the event (int)
                    targetClassCode: class code of the bytes log file tool who raised the event (int)

                target tool information:
                    targetToolId: toolId of the target bytes log file tool (int)
                    targetToolType: toolType of the target bytes log file tool (str)
                    targetToolName: toolName of the target bytes log file tool (str)
                    targetToolVersion: toolVersion of the target bytes log file tool (str)

                file information:
                    filePath: path of the file concerned by the operation, never its content (str)
                    fileAction: file operation performed (str: append, read, rotate, or another action of the file tool)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: BytesLogFileToolEvent)
                    __init_from_json__: method used for initialize the class from json value (return: BytesLogFileToolEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: BytesLogFileToolEvent)

                set methods:
                    set_target_from_tool: method used for set target class and tool information from a BytesLogFileTool instance, refuse other instance (return: bool)
    """

    def __init__(self, filePath: str = "", fileAction: str = "", targetToolId: int = 0, targetToolType: str = "", targetToolName: str = "", targetToolVersion: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "bytesLogFileToolEvent", event: str = "bytes log file tool event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "BytesLogFileToolEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BytesLogFileToolEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            BytesFileToolEvent.__init__(self,
                                        filePath=filePath,
                                        fileAction=fileAction,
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
        except Exception as error:
            raise error

    ###methods###
    """set methods"""
    def set_target_from_tool(self, targetTool: BytesLogFileTool):
        """
            method used for set target class and tool information from a BytesLogFileTool instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetTool, BytesLogFileTool):
                if BytesFileToolEvent.set_target_from_tool(self, targetTool):
                    success = True

        return success