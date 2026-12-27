"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileStateError
    target = LogFileTarget()
    mothers = (FileStateError, LogFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "logFileStateError",
        "event": "log file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file state error",
        "classDescription": "class contained all basic information/functinality of all log file state error of the core"
    }
