"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileCopied
    target = EncryptedFileTarget()
    mothers = (FileCopied, EncryptedFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "encryptedFileManipulationEvent",
        "event": "encrypted file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file copied event",
        "classDescription": "class contained all basic information/functinality of an encrypted file copied event"
    }
