"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileLockedError
    target = EncryptedFileTarget()
    mothers = (FileLockedError, EncryptedFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedFileStateError",
        "event": "encrypted file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of encrypted file locked error",
        "classDescription": "class contained all basic information/functinality of an encrypted file locked error"
    }
