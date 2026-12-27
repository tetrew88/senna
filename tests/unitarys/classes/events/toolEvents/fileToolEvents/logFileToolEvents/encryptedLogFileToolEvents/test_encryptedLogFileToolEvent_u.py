"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.encryptedLogFileToolEvents.encryptedLogFileToolEvent import *
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileToolEvent
    target = ToolTarget(EncryptedLogFileTool)
    mothers = (EncryptedFileToolEvent, LogFileToolEvent)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "encryptedLogFileToolEvent",
        "event": "encrypted log file tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file tool event",
        "classDescription": "class contained all basic information/functinality of all encrypted log file tool event of the core"
    }
