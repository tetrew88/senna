"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFilePriorityError
    target = LogFileTarget()
    mothers = (FilePriorityError, LogFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "logFileStateError",
        "event": "log file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of log file priority error",
        "classDescription": "class contained all basic information/functinality of a log file priority error"
    }
