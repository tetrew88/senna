"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileInactiveError
    target = JsonFileTarget()
    mothers = (FileInactiveError, JsonFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonFileStateError",
        "event": "json file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json file inactive error",
        "classDescription": "class contained all basic information/functinality of a json file inactive error"
    }
