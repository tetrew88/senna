"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionSerializationEvents.scenarioActionDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionDeserialized
    target = ScenarioActionTarget()
    mothers = (ScenarioActionSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioActionSerializationEvent",
        "event": "scenario action deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action deserialized event",
        "classDescription": "class contained all basic information/functinality of a scenario action deserialized event"
    }
