"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileAccessEvent
    target = EncryptedFileTarget()
    mothers = (FileAccessEvent, EncryptedFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedFileAccessEvent",
        "event": "encrypted file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file access event",
        "classDescription": "class contained all basic information/functinality of an encrypted file access event"
    }
