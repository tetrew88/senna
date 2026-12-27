"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileUnlocked
    target = EncryptedFileTarget()
    mothers = (FileUnlocked, EncryptedFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedFileStateEvent",
        "event": "encrypted file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file unlocked event",
        "classDescription": "class contained all basic information/functinality of an encrypted file unlocked event"
    }
