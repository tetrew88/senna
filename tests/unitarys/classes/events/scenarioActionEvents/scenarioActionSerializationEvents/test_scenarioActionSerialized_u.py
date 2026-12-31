"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionSerializationEvents.scenarioActionSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionSerialized
    target = ScenarioActionTarget()
    mothers = (ScenarioActionSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioActionSerializationEvent",
        "event": "scenario action serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action serialized event",
        "classDescription": "class contained all basic information/functinality of a scenario action serialized event"
    }
