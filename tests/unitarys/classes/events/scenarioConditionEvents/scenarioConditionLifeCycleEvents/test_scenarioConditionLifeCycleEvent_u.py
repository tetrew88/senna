"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionLifeCycleEvent
    target = ScenarioConditionTarget()
    mothers = (ClassLifeCycleEvent, ScenarioConditionEvent)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleEvent",
        "event": "scenario condition life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition life cycle event",
        "classDescription": "class contained all basic information/functinality of a scenario condition life cycle event"
    }
