"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileOperationEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileOperationEvent, LogFileOperationEvent, EncryptedLogFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedLogFileOperationEvent",
        "event": "encrypted log file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file operation event",
        "classDescription": "class contained all basic information/functinality of all encrypted log file operation event of the core"
    }
