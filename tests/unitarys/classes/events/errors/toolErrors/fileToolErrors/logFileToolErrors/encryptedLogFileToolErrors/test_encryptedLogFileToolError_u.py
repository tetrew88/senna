"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.encryptedLogFileToolErrors.encryptedLogFileToolError import *
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileToolError
    target = ToolTarget(EncryptedLogFileTool)
    mothers = (EncryptedLogFileToolEvent, EncryptedFileToolError, LogFileToolError)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "encryptedLogFileToolError",
        "event": "encrypted log file tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file tool error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file tool error of the core"
    }
