"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedDisableJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedDisableJsonFile, FailedDisableLogFile, JsonLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonLogFileStateError",
        "event": "failed disable json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable json log file error",
        "classDescription": "class contained all basic information/functinality of a failed disable json log file error"
    }
