"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.failedAppendEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedAppendEncryptedFile, FailedAppendLogFile, EncryptedLogFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "encryptedLogFileWriteError",
        "event": "failed append encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed append encrypted log file error"
    }
