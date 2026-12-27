"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedRenameEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedRenameEncryptedFile, FailedRenameLogFile, EncryptedLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "encryptedLogFileManipulationError",
        "event": "failed rename encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed rename encrypted log file error"
    }
