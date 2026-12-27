"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileManipulationEvent
    target = EncryptedFileTarget()
    mothers = (FileManipulationEvent, EncryptedFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "encryptedFileManipulationEvent",
        "event": "encrypted file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file manipulation event",
        "classDescription": "class contained all basic information/functinality of an encrypted file manipulation event"
    }
