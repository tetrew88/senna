"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedActivateLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateLogFile
    target = LogFileTarget()
    mothers = (FailedActivateFile, LogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "logFileStateError",
        "event": "failed activate log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate log file error",
        "classDescription": "class contained all basic information/functinality of a failed activate log file error"
    }
