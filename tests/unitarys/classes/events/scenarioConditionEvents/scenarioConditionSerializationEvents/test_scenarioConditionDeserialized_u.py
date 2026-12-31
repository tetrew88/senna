"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionSerializationEvents.scenarioConditionDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionDeserialized
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioConditionSerializationEvent",
        "event": "scenario condition deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition deserialized event",
        "classDescription": "class contained all basic information/functinality of a scenario condition deserialized event"
    }
