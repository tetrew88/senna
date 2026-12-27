"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileStateError
    target = JsonFileTarget()
    mothers = (FileStateError, JsonFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonFileStateError",
        "event": "json file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file state error",
        "classDescription": "class contained all basic information/functinality of all json file state error of the core"
    }
