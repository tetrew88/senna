"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionUpdated
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleEvent",
        "event": "scenario condition updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition updated event",
        "classDescription": "class contained all basic information/functinality of a scenario condition updated event"
    }
