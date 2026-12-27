"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileOperationError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileOperationError, LogFileOperationError, EncryptedLogFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedLogFileOperationError",
        "event": "encrypted log file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file operation error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file operation error of the core"
    }
