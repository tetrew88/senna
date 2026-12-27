"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileRotated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileRotated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileRotated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileRotated
    target = EncryptedLogFileTarget()
    mothers = (LogFileRotated, EncryptedLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rotate",
        "eventType": "encryptedLogFileManipulationEvent",
        "event": "encrypted log file rotated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file rotated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file rotated event"
    }
