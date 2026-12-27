"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedChangeEncryptedFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeEncryptedFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeEncryptedFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeEncryptedFileState
    target = EncryptedFileTarget()
    mothers = (FailedChangeFileState, EncryptedFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedFileStateError",
        "event": "failed change encrypted file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change encrypted file state error",
        "classDescription": "class contained all basic information/functinality of a failed change encrypted file state error"
    }
