"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedActivateJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedActivateJsonFile, FailedActivateLogFile, JsonLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonLogFileStateError",
        "event": "failed activate json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate json log file error",
        "classDescription": "class contained all basic information/functinality of a failed activate json log file error"
    }
