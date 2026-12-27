"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileRenamed
    target = EncryptedFileTarget()
    mothers = (FileRenamed, EncryptedFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "encryptedFileManipulationEvent",
        "event": "encrypted file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file renamed event",
        "classDescription": "class contained all basic information/functinality of an encrypted file renamed event"
    }
