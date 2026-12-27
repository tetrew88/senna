"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedUnlockLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockLogFile
    target = LogFileTarget()
    mothers = (FailedUnlockFile, LogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "logFileStateError",
        "event": "failed unlock log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock log file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock log file error"
    }
