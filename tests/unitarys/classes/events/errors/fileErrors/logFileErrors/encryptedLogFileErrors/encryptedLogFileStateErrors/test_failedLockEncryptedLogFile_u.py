"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedLockEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedLockEncryptedFile, FailedLockLogFile, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedLogFileStateError",
        "event": "failed lock encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed lock encrypted log file error"
    }
