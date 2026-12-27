"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileInactiveError
    target = EncryptedFileTarget()
    mothers = (FileInactiveError, EncryptedFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedFileStateError",
        "event": "encrypted file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted file inactive error",
        "classDescription": "class contained all basic information/functinality of an encrypted file inactive error"
    }
