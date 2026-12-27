"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.logFileToolEvent import *
from classes.tools.fileTools.logFileTools.logFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileToolEvent
    target = ToolTarget(LogFileTool)
    mothers = (FileToolEvent,)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "logFileToolEvent",
        "event": "log file tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file tool event",
        "classDescription": "class contained all basic information/functinality of all log file tool event of the core"
    }
