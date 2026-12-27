"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileWriteEvents.encryptedLogFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileWriteEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileWriteEvent, LogFileWriteEvent, EncryptedLogFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedLogFileWriteEvent",
        "event": "encrypted log file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file write event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file write event"
    }
