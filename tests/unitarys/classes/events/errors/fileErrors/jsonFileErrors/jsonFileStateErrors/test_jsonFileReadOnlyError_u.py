"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileReadOnlyError
    target = JsonFileTarget()
    mothers = (FileReadOnlyError, JsonFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonFileStateError",
        "event": "json file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of json file read only error",
        "classDescription": "class contained all basic information/functinality of a json file read only error"
    }
