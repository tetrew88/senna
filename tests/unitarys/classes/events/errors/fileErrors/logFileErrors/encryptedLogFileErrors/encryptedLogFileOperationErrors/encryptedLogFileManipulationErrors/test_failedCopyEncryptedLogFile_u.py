"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedCopyEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedCopyEncryptedFile, FailedCopyLogFile, EncryptedLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "encryptedLogFileManipulationError",
        "event": "failed copy encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed copy encrypted log file error"
    }
