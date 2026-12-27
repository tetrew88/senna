"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFilePriorityError
    target = JsonLogFileTarget()
    mothers = (JsonFilePriorityError, LogFilePriorityError, JsonLogFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "jsonLogFileStateError",
        "event": "json log file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of json log file priority error",
        "classDescription": "class contained all basic information/functinality of a json log file priority error"
    }
