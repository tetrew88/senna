"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileRenamed
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileRenamed, LogFileRenamed, EncryptedLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "encryptedLogFileManipulationEvent",
        "event": "encrypted log file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file renamed event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file renamed event"
    }
