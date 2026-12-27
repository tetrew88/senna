"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedChangeJsonLogFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeJsonLogFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeJsonLogFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeJsonLogFileState
    target = JsonLogFileTarget()
    mothers = (FailedChangeJsonFileState, FailedChangeLogFileState, JsonLogFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonLogFileStateError",
        "event": "failed change json log file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change json log file state error",
        "classDescription": "class contained all basic information/functinality of a failed change json log file state error"
    }
