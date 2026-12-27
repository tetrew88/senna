"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileStateChanged
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileStateChanged, LogFileStateChanged, EncryptedLogFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedLogFileStateEvent",
        "event": "encrypted log file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file state changed event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file state changed event"
    }
