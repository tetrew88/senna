"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.encryptedLogFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileWriteError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileWriteError, LogFileWriteError, EncryptedLogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedLogFileWriteError",
        "event": "encrypted log file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted log file write error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file write error of the core"
    }
