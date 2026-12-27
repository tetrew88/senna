"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileReadOnlyError
    target = EncryptedFileTarget()
    mothers = (FileReadOnlyError, EncryptedFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedFileStateError",
        "event": "encrypted file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of encrypted file read only error",
        "classDescription": "class contained all basic information/functinality of an encrypted file read only error"
    }
