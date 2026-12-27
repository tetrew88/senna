"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileUnlocked
    target = JsonFileTarget()
    mothers = (FileUnlocked, JsonFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonFileStateEvent",
        "event": "json file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file unlocked event",
        "classDescription": "class contained all basic information/functinality of a json file unlocked event"
    }
