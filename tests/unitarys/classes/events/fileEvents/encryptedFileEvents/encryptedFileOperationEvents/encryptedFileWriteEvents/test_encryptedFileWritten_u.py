"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileWriteEvents.encryptedFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileWritten
    target = EncryptedFileTarget()
    mothers = (FileWritten, EncryptedFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "encryptedFileWriteEvent",
        "event": "encrypted file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file written event",
        "classDescription": "class contained all basic information/functinality of an encrypted file written event"
    }
