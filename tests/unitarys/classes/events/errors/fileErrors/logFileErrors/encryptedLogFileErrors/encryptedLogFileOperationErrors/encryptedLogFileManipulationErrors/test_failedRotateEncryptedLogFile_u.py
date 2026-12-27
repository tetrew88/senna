"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedRotateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRotateEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRotateEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRotateEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedRotateLogFile, EncryptedLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rotate",
        "eventType": "encryptedLogFileManipulationError",
        "event": "failed rotate encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rotate encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed rotate encrypted log file error"
    }
