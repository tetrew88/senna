"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileActiveError
    target = LogFileTarget()
    mothers = (FileActiveError, LogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "logFileStateError",
        "event": "log file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of log file active error",
        "classDescription": "class contained all basic information/functinality of a log file active error"
    }
