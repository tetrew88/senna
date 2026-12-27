"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFilePriorityChanged
    target = JsonConfigFileTarget()
    mothers = (JsonFilePriorityChanged, ConfigFilePriorityChanged, JsonConfigFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "jsonConfigFileStateEvent",
        "event": "json config file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file priority changed event",
        "classDescription": "class contained all basic information/functinality of a json config file priority changed event"
    }
