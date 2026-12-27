"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileReadOnlyError
    target = LogFileTarget()
    mothers = (FileReadOnlyError, LogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "logFileStateError",
        "event": "log file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of log file read only error",
        "classDescription": "class contained all basic information/functinality of a log file read only error"
    }
