"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedChangeLogFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeLogFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeLogFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeLogFileState
    target = LogFileTarget()
    mothers = (FailedChangeFileState, LogFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "logFileStateError",
        "event": "failed change log file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change log file state error",
        "classDescription": "class contained all basic information/functinality of a failed change log file state error"
    }
