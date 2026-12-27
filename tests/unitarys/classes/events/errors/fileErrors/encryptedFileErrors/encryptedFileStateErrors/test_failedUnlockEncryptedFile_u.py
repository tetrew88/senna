"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedUnlockEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedUnlockFile, EncryptedFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedFileStateError",
        "event": "failed unlock encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock encrypted file error"
    }
