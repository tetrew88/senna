"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedChangeJsonLogFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeJsonLogFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeJsonLogFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeJsonLogFilePriority
    target = JsonLogFileTarget()
    mothers = (FailedChangeJsonFilePriority, FailedChangeLogFilePriority, JsonLogFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "jsonLogFileStateError",
        "event": "failed change json log file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change json log file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change json log file priority error"
    }
