"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedAnalyzeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAnalyzeEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAnalyzeEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAnalyzeEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedAnalyzeEncryptedFile, FailedAnalyzeLogFile, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed analyze encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed analyze encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed analyze encrypted log file error"
    }
