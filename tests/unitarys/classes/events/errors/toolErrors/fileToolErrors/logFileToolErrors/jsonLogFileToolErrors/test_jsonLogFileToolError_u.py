"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.jsonLogFileToolErrors.jsonLogFileToolError import *
from classes.tools.fileTools.logFileTools.jsonLogFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileToolError
    target = ToolTarget(JsonLogFileTool)
    mothers = (JsonLogFileToolEvent, JsonFileToolError, LogFileToolError)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "jsonLogFileToolError",
        "event": "json log file tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file tool error",
        "classDescription": "class contained all basic information/functinality of all json log file tool error of the core"
    }
