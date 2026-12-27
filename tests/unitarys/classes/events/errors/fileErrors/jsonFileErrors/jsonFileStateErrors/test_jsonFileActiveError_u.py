"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileActiveError
    target = JsonFileTarget()
    mothers = (FileActiveError, JsonFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonFileStateError",
        "event": "json file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json file active error",
        "classDescription": "class contained all basic information/functinality of a json file active error"
    }
