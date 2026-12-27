"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.bytesLogFileToolEvents.bytesLogFileToolEvent import *
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileToolEvent
    target = ToolTarget(BytesLogFileTool)
    mothers = (BytesFileToolEvent, LogFileToolEvent)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "bytesLogFileToolEvent",
        "event": "bytes log file tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file tool event",
        "classDescription": "class contained all basic information/functinality of all bytes log file tool event of the core"
    }
