"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedLockEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedLockFile, EncryptedFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedFileStateError",
        "event": "failed lock encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed lock encrypted file error"
    }
