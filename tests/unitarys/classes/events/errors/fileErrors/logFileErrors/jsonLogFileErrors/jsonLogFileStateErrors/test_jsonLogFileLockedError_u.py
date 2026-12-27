"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileLockedError
    target = JsonLogFileTarget()
    mothers = (JsonFileLockedError, LogFileLockedError, JsonLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonLogFileStateError",
        "event": "json log file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of json log file locked error",
        "classDescription": "class contained all basic information/functinality of a json log file locked error"
    }
