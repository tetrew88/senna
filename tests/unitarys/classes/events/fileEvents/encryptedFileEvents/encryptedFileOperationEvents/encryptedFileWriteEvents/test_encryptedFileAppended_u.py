"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileWriteEvents.encryptedFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileAppended
    target = EncryptedFileTarget()
    mothers = (FileAppended, EncryptedFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "encryptedFileWriteEvent",
        "event": "encrypted file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file appended event",
        "classDescription": "class contained all basic information/functinality of an encrypted file appended event"
    }
