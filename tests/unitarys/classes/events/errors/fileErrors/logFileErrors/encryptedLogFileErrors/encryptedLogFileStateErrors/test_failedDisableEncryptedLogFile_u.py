"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedDisableEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedDisableEncryptedFile, FailedDisableLogFile, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedLogFileStateError",
        "event": "failed disable encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed disable encrypted log file error"
    }
