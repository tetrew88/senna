"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileStateError
    target = EncryptedFileTarget()
    mothers = (FileStateError, EncryptedFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedFileStateError",
        "event": "encrypted file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file state error",
        "classDescription": "class contained all basic information/functinality of all encrypted file state error of the core"
    }
