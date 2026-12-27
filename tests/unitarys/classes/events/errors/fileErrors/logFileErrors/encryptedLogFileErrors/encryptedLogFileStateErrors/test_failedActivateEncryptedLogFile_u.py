"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedActivateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedActivateEncryptedFile, FailedActivateLogFile, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedLogFileStateError",
        "event": "failed activate encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed activate encrypted log file error"
    }
