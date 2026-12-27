"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileExpired
    target = JsonConfigFileTarget()
    mothers = (JsonFileExpired, ConfigFileExpired, JsonConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleEvent",
        "event": "json config file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file expired event",
        "classDescription": "class contained all basic information/functinality of a json config file expired event"
    }
