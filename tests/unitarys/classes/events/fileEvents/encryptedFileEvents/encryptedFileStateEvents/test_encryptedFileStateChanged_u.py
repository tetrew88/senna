"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileStateChanged
    target = EncryptedFileTarget()
    mothers = (FileStateChanged, EncryptedFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedFileStateEvent",
        "event": "encrypted file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file state changed event",
        "classDescription": "class contained all basic information/functinality of an encrypted file state changed event"
    }
