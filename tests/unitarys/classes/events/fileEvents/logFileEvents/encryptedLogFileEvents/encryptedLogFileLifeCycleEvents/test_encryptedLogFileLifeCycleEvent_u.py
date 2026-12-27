"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileLifeCycleEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileLifeCycleEvent, LogFileLifeCycleEvent, EncryptedLogFileEvent)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleEvent",
        "event": "encrypted log file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file life cycle event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file life cycle event"
    }
