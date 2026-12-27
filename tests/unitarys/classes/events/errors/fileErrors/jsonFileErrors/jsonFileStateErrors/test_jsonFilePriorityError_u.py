"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFilePriorityError
    target = JsonFileTarget()
    mothers = (FilePriorityError, JsonFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "jsonFileStateError",
        "event": "json file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of json file priority error",
        "classDescription": "class contained all basic information/functinality of a json file priority error"
    }
