"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileCopied
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileCopied, LogFileCopied, EncryptedLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "encryptedLogFileManipulationEvent",
        "event": "encrypted log file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file copied event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file copied event"
    }
