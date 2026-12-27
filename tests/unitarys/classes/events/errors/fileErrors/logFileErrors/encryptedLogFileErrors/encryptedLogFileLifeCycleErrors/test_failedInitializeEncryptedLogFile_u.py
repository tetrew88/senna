"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedInitializeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedInitializeEncryptedFile, FailedInitializeLogFile, EncryptedLogFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleError",
        "event": "failed initialize encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize encrypted log file error"
    }
