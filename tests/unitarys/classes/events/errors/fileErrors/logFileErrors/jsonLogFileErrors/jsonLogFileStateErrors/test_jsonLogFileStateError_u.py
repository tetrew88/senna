"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileStateError
    target = JsonLogFileTarget()
    mothers = (JsonFileStateError, LogFileStateError, JsonLogFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonLogFileStateError",
        "event": "json log file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file state error",
        "classDescription": "class contained all basic information/functinality of all json log file state error of the core"
    }
