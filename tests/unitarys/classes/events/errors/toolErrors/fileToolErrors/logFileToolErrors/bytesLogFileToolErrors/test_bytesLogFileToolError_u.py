"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.bytesLogFileToolErrors.bytesLogFileToolError import *
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileToolError
    target = ToolTarget(BytesLogFileTool)
    mothers = (BytesLogFileToolEvent, BytesFileToolError, LogFileToolError)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "bytesLogFileToolError",
        "event": "bytes log file tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file tool error",
        "classDescription": "class contained all basic information/functinality of all bytes log file tool error of the core"
    }
