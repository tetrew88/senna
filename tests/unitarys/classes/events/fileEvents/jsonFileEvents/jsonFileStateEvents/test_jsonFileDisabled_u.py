"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileDisabled
    target = JsonFileTarget()
    mothers = (FileDisabled, JsonFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonFileStateEvent",
        "event": "json file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file disabled event",
        "classDescription": "class contained all basic information/functinality of a json file disabled event"
    }
