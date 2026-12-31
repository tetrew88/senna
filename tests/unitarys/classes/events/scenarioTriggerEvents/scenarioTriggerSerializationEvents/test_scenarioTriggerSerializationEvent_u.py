"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerSerializationEvents.scenarioTriggerSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerSerializationEvent
    target = ScenarioTriggerTarget()
    mothers = (ClassSerializationEvent, ScenarioTriggerEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioTriggerSerializationEvent",
        "event": "scenario trigger serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger serialization event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger serialization event"
    }
