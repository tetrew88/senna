"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedDeleteEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedDeleteEncryptedFile, FailedDeleteLogFile, EncryptedLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "encryptedLogFileManipulationError",
        "event": "failed delete encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed delete encrypted log file error"
    }
