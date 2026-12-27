"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileOperationEvent
    target = EncryptedFileTarget()
    mothers = (FileOperationEvent, EncryptedFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedFileOperationEvent",
        "event": "encrypted file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file operation event",
        "classDescription": "class contained all basic information/functinality of all encrypted file operation event of the core"
    }
