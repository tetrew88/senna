"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedMoveEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedMoveEncryptedFile, FailedMoveLogFile, EncryptedLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "encryptedLogFileManipulationError",
        "event": "failed move encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed move encrypted log file error"
    }
