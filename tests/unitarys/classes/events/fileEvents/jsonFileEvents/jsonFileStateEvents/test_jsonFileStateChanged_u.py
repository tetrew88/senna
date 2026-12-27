"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileStateChanged
    target = JsonFileTarget()
    mothers = (FileStateChanged, JsonFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonFileStateEvent",
        "event": "json file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file state changed event",
        "classDescription": "class contained all basic information/functinality of a json file state changed event"
    }
