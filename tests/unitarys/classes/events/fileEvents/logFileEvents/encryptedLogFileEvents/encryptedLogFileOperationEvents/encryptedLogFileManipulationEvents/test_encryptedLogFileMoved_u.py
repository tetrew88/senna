"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileMoved
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileMoved, LogFileMoved, EncryptedLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "encryptedLogFileManipulationEvent",
        "event": "encrypted log file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file moved event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file moved event"
    }
