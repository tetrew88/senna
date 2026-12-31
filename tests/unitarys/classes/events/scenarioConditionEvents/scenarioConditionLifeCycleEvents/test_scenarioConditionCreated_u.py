"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionCreated
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleEvent",
        "event": "scenario condition created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition created event",
        "classDescription": "class contained all basic information/functinality of a scenario condition created event"
    }
