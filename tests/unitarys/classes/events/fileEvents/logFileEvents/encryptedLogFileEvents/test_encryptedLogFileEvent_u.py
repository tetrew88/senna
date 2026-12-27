"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileEvent, LogFileEvent)
    defaultValues = {
        "eventType": "encryptedLogFileEvent",
        "event": "encrypted log file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file event",
        "classDescription": "class contained all basic information/functinality of all encrypted log file event of the core"
    }
