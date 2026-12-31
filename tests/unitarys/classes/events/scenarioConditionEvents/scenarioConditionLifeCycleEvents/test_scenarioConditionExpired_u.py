"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionExpired
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleEvent",
        "event": "scenario condition expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition expired event",
        "classDescription": "class contained all basic information/functinality of a scenario condition expired event"
    }
