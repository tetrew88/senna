"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileMoved
    target = EncryptedFileTarget()
    mothers = (FileMoved, EncryptedFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "encryptedFileManipulationEvent",
        "event": "encrypted file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file moved event",
        "classDescription": "class contained all basic information/functinality of an encrypted file moved event"
    }
