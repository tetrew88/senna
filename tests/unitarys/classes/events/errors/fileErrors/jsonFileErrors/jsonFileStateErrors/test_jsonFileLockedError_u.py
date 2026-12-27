"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileLockedError
    target = JsonFileTarget()
    mothers = (FileLockedError, JsonFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonFileStateError",
        "event": "json file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of json file locked error",
        "classDescription": "class contained all basic information/functinality of a json file locked error"
    }
