"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionSerializationEvents.scenarioConditionSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionSerialized
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioConditionSerializationEvent",
        "event": "scenario condition serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition serialized event",
        "classDescription": "class contained all basic information/functinality of a scenario condition serialized event"
    }
