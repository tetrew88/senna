"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileActiveError
    target = JsonLogFileTarget()
    mothers = (JsonFileActiveError, LogFileActiveError, JsonLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonLogFileStateError",
        "event": "json log file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json log file active error",
        "classDescription": "class contained all basic information/functinality of a json log file active error"
    }
