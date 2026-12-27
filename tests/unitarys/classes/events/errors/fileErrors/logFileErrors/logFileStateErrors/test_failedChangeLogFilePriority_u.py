"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedChangeLogFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeLogFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeLogFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeLogFilePriority
    target = LogFileTarget()
    mothers = (FailedChangeFilePriority, LogFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "logFileStateError",
        "event": "failed change log file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change log file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change log file priority error"
    }
