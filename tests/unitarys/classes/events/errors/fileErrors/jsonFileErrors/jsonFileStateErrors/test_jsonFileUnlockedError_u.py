"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileUnlockedError
    target = JsonFileTarget()
    mothers = (FileUnlockedError, JsonFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonFileStateError",
        "event": "json file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json file unlocked error",
        "classDescription": "class contained all basic information/functinality of a json file unlocked error"
    }
