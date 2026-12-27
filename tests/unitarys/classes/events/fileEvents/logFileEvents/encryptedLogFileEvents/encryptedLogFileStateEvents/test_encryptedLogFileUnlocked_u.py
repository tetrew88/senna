"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileUnlocked
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileUnlocked, LogFileUnlocked, EncryptedLogFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedLogFileStateEvent",
        "event": "encrypted log file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file unlocked event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file unlocked event"
    }
