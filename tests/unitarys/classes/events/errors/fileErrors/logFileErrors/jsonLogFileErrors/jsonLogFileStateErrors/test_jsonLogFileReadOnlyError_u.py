"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileReadOnlyError
    target = JsonLogFileTarget()
    mothers = (JsonFileReadOnlyError, LogFileReadOnlyError, JsonLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonLogFileStateError",
        "event": "json log file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of json log file read only error",
        "classDescription": "class contained all basic information/functinality of a json log file read only error"
    }
