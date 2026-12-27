"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileWriteEvents.encryptedFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileWriteEvent
    target = EncryptedFileTarget()
    mothers = (FileWriteEvent, EncryptedFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedFileWriteEvent",
        "event": "encrypted file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file write event",
        "classDescription": "class contained all basic information/functinality of an encrypted file write event"
    }
