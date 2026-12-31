"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioSerializationEvents.scenarioDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioDeserialized
    target = ScenarioTarget()
    mothers = (ScenarioSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioSerializationEvent",
        "event": "scenario deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario deserialized event",
        "classDescription": "class contained all basic information/functinality of a scenario deserialized event"
    }
