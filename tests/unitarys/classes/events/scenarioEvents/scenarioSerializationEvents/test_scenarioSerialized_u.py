"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioSerializationEvents.scenarioSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioSerialized
    target = ScenarioTarget()
    mothers = (ScenarioSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioSerializationEvent",
        "event": "scenario serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario serialized event",
        "classDescription": "class contained all basic information/functinality of a scenario serialized event"
    }
