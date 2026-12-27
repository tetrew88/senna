"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileStateChanged
    target = JsonConfigFileTarget()
    mothers = (JsonFileStateChanged, ConfigFileStateChanged, JsonConfigFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonConfigFileStateEvent",
        "event": "json config file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file state changed event",
        "classDescription": "class contained all basic information/functinality of a json config file state changed event"
    }
