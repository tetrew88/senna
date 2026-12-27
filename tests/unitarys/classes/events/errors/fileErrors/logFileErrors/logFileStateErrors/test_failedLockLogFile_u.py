"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedLockLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockLogFile
    target = LogFileTarget()
    mothers = (FailedLockFile, LogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "logFileStateError",
        "event": "failed lock log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock log file error",
        "classDescription": "class contained all basic information/functinality of a failed lock log file error"
    }
