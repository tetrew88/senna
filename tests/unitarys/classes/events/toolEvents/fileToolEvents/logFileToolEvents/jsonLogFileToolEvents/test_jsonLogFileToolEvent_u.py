"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.jsonLogFileToolEvents.jsonLogFileToolEvent import *
from classes.tools.fileTools.logFileTools.jsonLogFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileToolEvent
    target = ToolTarget(JsonLogFileTool)
    mothers = (JsonFileToolEvent, LogFileToolEvent)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "jsonLogFileToolEvent",
        "event": "json log file tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file tool event",
        "classDescription": "class contained all basic information/functinality of all json log file tool event of the core"
    }
