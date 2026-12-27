"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileEvent
    target = EncryptedFileTarget()
    mothers = (FileEvent,)
    defaultValues = {
        "eventType": "encryptedFileEvent",
        "event": "encrypted file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file event",
        "classDescription": "class contained all basic information/functinality of all encrypted file event of the core"
    }
