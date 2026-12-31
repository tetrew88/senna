"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionSerializationEvents.scenarioConditionSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionSerializationEvent
    target = ScenarioConditionTarget()
    mothers = (ClassSerializationEvent, ScenarioConditionEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioConditionSerializationEvent",
        "event": "scenario condition serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition serialization event",
        "classDescription": "class contained all basic information/functinality of a scenario condition serialization event"
    }
