"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileDeleted
    target = EncryptedFileTarget()
    mothers = (FileDeleted, EncryptedFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "encryptedFileManipulationEvent",
        "event": "encrypted file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file deleted event",
        "classDescription": "class contained all basic information/functinality of an encrypted file deleted event"
    }
