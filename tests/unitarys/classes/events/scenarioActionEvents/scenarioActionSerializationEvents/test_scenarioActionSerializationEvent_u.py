"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionSerializationEvents.scenarioActionSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionSerializationEvent
    target = ScenarioActionTarget()
    mothers = (ClassSerializationEvent, ScenarioActionEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioActionSerializationEvent",
        "event": "scenario action serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action serialization event",
        "classDescription": "class contained all basic information/functinality of a scenario action serialization event"
    }
