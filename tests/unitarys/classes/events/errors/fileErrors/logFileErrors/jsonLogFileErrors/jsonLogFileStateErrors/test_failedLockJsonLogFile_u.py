"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedLockJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedLockJsonFile, FailedLockLogFile, JsonLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonLogFileStateError",
        "event": "failed lock json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock json log file error",
        "classDescription": "class contained all basic information/functinality of a failed lock json log file error"
    }
