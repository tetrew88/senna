"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileStateEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileStateEvent, ConfigFileStateEvent, JsonConfigFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonConfigFileStateEvent",
        "event": "json config file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file state event",
        "classDescription": "class contained all basic information/functinality of a json config file state event"
    }
