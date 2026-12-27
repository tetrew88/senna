"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileManipulationEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileManipulationEvent, LogFileManipulationEvent, EncryptedLogFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "encryptedLogFileManipulationEvent",
        "event": "encrypted log file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file manipulation event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file manipulation event"
    }
