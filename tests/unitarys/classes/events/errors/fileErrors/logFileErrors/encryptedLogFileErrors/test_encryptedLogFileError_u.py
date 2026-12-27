"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedLogFileEvent, EncryptedFileError, LogFileError)
    defaultValues = {
        "eventType": "encryptedLogFileError",
        "event": "encrypted log file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file error of the core"
    }
