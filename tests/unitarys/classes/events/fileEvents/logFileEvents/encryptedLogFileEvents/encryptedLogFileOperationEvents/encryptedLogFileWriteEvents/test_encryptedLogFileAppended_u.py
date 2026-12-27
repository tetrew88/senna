"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileWriteEvents.encryptedLogFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileAppended
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileAppended, LogFileAppended, EncryptedLogFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "encryptedLogFileWriteEvent",
        "event": "encrypted log file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file appended event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file appended event"
    }
