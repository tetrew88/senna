"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileInactiveError
    target = JsonLogFileTarget()
    mothers = (JsonFileInactiveError, LogFileInactiveError, JsonLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonLogFileStateError",
        "event": "json log file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json log file inactive error",
        "classDescription": "class contained all basic information/functinality of a json log file inactive error"
    }
