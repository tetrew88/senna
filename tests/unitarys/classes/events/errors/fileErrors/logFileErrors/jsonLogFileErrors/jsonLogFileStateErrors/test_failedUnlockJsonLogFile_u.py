"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedUnlockJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedUnlockJsonFile, FailedUnlockLogFile, JsonLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonLogFileStateError",
        "event": "failed unlock json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock json log file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock json log file error"
    }
