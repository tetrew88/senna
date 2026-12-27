"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedDisableEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedDisableFile, EncryptedFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedFileStateError",
        "event": "failed disable encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed disable encrypted file error"
    }
