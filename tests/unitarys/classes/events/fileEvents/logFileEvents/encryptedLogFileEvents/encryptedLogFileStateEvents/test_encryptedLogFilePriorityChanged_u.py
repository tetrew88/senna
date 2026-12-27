"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFilePriorityChanged
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFilePriorityChanged, LogFilePriorityChanged, EncryptedLogFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "encryptedLogFileStateEvent",
        "event": "encrypted log file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file priority changed event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file priority changed event"
    }
