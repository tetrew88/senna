"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedCreateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedCreateEncryptedFile, FailedCreateLogFile, EncryptedLogFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleError",
        "event": "failed create encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed create encrypted log file error"
    }
