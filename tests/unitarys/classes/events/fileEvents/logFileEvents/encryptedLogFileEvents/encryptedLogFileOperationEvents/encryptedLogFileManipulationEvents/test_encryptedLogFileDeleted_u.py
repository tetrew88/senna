"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileDeleted
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileDeleted, LogFileDeleted, EncryptedLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "encryptedLogFileManipulationEvent",
        "event": "encrypted log file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file deleted event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file deleted event"
    }
