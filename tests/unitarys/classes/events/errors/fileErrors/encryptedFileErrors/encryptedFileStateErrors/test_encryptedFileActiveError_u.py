"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileActiveError
    target = EncryptedFileTarget()
    mothers = (FileActiveError, EncryptedFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedFileStateError",
        "event": "encrypted file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted file active error",
        "classDescription": "class contained all basic information/functinality of an encrypted file active error"
    }
