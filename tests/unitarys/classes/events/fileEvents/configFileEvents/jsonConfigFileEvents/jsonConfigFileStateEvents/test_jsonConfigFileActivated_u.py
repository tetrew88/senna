"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileActivated
    target = JsonConfigFileTarget()
    mothers = (JsonFileActivated, ConfigFileActivated, JsonConfigFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonConfigFileStateEvent",
        "event": "json config file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file activated event",
        "classDescription": "class contained all basic information/functinality of a json config file activated event"
    }
