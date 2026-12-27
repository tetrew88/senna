"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileLockedError
    target = LogFileTarget()
    mothers = (FileLockedError, LogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "logFileStateError",
        "event": "log file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of log file locked error",
        "classDescription": "class contained all basic information/functinality of a log file locked error"
    }
