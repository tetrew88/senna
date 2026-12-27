"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedChangeEncryptedFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeEncryptedFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeEncryptedFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeEncryptedFilePriority
    target = EncryptedFileTarget()
    mothers = (FailedChangeFilePriority, EncryptedFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "encryptedFileStateError",
        "event": "failed change encrypted file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change encrypted file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change encrypted file priority error"
    }
