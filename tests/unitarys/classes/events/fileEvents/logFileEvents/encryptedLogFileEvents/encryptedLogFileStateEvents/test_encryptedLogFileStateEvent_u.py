"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileStateEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileStateEvent, LogFileStateEvent, EncryptedLogFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedLogFileStateEvent",
        "event": "encrypted log file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file state event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file state event"
    }
