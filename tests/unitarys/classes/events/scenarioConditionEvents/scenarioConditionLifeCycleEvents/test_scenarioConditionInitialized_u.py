"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionInitialized
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleEvent",
        "event": "scenario condition initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition initialized event",
        "classDescription": "class contained all basic information/functinality of a scenario condition initialized event"
    }
