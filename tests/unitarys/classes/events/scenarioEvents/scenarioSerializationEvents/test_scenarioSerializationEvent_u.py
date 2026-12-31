"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioSerializationEvents.scenarioSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioSerializationEvent
    target = ScenarioTarget()
    mothers = (ClassSerializationEvent, ScenarioEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioSerializationEvent",
        "event": "scenario serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario serialization event",
        "classDescription": "class contained all basic information/functinality of a scenario serialization event"
    }
