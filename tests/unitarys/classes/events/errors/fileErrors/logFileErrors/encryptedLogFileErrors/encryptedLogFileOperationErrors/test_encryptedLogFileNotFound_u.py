"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileNotFound
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileNotFound, LogFileNotFound, EncryptedLogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedLogFileOperationError",
        "event": "encrypted log file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of encrypted log file not found error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file not found error"
    }
