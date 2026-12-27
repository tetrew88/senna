"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileDisabled
    target = JsonConfigFileTarget()
    mothers = (JsonFileDisabled, ConfigFileDisabled, JsonConfigFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonConfigFileStateEvent",
        "event": "json config file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file disabled event",
        "classDescription": "class contained all basic information/functinality of a json config file disabled event"
    }
