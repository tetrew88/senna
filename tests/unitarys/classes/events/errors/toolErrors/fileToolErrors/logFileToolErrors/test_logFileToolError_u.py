"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.logFileToolError import *
from classes.tools.fileTools.logFileTools.logFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileToolError
    target = ToolTarget(LogFileTool)
    mothers = (LogFileToolEvent, FileToolError)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "logFileToolError",
        "event": "log file tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file tool error",
        "classDescription": "class contained all basic information/functinality of all log file tool error of the core"
    }
