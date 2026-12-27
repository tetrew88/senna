"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileWriteEvents.encryptedLogFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileWritten
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileWritten, LogFileWritten, EncryptedLogFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "encryptedLogFileWriteEvent",
        "event": "encrypted log file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file written event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file written event"
    }
