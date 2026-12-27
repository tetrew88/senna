"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileUnlocked
    target = JsonConfigFileTarget()
    mothers = (JsonFileUnlocked, ConfigFileUnlocked, JsonConfigFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonConfigFileStateEvent",
        "event": "json config file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file unlocked event",
        "classDescription": "class contained all basic information/functinality of a json config file unlocked event"
    }
