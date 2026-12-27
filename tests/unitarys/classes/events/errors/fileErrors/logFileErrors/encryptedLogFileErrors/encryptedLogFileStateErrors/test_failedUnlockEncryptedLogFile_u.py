"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedUnlockEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedUnlockEncryptedFile, FailedUnlockLogFile, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedLogFileStateError",
        "event": "failed unlock encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock encrypted log file error"
    }
