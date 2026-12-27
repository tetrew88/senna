"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedCloneEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedCloneEncryptedFile, FailedCloneLogFile, EncryptedLogFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleError",
        "event": "failed clone encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed clone encrypted log file error"
    }
