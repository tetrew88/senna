"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerSerializationEvents.scenarioTriggerSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerSerialized
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "scenarioTriggerSerializationEvent",
        "event": "scenario trigger serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger serialized event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger serialized event"
    }
