"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileLifeCycleEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileLifeCycleEvent, ConfigFileLifeCycleEvent, JsonConfigFileEvent)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleEvent",
        "event": "json config file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file life cycle event",
        "classDescription": "class contained all basic information/functinality of a json config file life cycle event"
    }
