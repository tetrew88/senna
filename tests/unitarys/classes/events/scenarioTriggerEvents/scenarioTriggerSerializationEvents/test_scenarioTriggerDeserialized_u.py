"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerSerializationEvents.scenarioTriggerDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerDeserialized
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioTriggerSerializationEvent",
        "event": "scenario trigger deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger deserialized event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger deserialized event"
    }
