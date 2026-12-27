"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFilePriorityChanged
    target = EncryptedFileTarget()
    mothers = (FilePriorityChanged, EncryptedFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "encryptedFileStateEvent",
        "event": "encrypted file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file priority changed event",
        "classDescription": "class contained all basic information/functinality of an encrypted file priority changed event"
    }
