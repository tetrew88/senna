"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileInitialized
    target = JsonConfigFileTarget()
    mothers = (JsonFileInitialized, ConfigFileInitialized, JsonConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleEvent",
        "event": "json config file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file initialized event",
        "classDescription": "class contained all basic information/functinality of a json config file initialized event"
    }
