"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFilePriorityError
    target = EncryptedFileTarget()
    mothers = (FilePriorityError, EncryptedFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "encryptedFileStateError",
        "event": "encrypted file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of encrypted file priority error",
        "classDescription": "class contained all basic information/functinality of an encrypted file priority error"
    }
