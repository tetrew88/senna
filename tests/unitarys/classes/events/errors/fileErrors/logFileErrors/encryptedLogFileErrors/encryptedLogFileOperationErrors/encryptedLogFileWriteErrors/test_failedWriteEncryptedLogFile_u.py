"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.failedWriteEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedWriteEncryptedFile, FailedWriteLogFile, EncryptedLogFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "encryptedLogFileWriteError",
        "event": "failed write encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed write encrypted log file error"
    }
