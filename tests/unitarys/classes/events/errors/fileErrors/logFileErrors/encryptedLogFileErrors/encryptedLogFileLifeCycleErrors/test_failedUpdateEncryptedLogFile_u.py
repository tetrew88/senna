"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedUpdateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedUpdateEncryptedFile, FailedUpdateLogFile, EncryptedLogFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleError",
        "event": "failed update encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted log file error"
    }
