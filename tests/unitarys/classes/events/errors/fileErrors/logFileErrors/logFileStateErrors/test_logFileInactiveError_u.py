"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileInactiveError
    target = LogFileTarget()
    mothers = (FileInactiveError, LogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "logFileStateError",
        "event": "log file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of log file inactive error",
        "classDescription": "class contained all basic information/functinality of a log file inactive error"
    }
