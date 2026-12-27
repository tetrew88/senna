"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileUnlockedError
    target = EncryptedFileTarget()
    mothers = (FileUnlockedError, EncryptedFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedFileStateError",
        "event": "encrypted file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted file unlocked error",
        "classDescription": "class contained all basic information/functinality of an encrypted file unlocked error"
    }
