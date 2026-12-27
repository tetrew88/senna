"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileAccessEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileAccessEvent, LogFileAccessEvent, EncryptedLogFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedLogFileAccessEvent",
        "event": "encrypted log file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file access event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file access event"
    }
