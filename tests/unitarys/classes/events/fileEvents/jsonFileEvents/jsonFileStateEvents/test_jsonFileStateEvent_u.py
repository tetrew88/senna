"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileStateEvent
    target = JsonFileTarget()
    mothers = (FileStateEvent, JsonFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonFileStateEvent",
        "event": "json file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file state event",
        "classDescription": "class contained all basic information/functinality of a json file state event"
    }
