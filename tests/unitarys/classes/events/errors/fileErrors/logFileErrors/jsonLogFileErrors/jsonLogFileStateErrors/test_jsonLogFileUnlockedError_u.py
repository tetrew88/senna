"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileUnlockedError
    target = JsonLogFileTarget()
    mothers = (JsonFileUnlockedError, LogFileUnlockedError, JsonLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonLogFileStateError",
        "event": "json log file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json log file unlocked error",
        "classDescription": "class contained all basic information/functinality of a json log file unlocked error"
    }
