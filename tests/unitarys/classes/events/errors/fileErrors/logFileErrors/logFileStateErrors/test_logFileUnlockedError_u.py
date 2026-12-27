"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileUnlockedError
    target = LogFileTarget()
    mothers = (FileUnlockedError, LogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "logFileStateError",
        "event": "log file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of log file unlocked error",
        "classDescription": "class contained all basic information/functinality of a log file unlocked error"
    }
