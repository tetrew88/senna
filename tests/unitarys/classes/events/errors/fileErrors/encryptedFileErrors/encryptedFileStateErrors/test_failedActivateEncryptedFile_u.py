"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedActivateEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedActivateFile, EncryptedFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedFileStateError",
        "event": "failed activate encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed activate encrypted file error"
    }
