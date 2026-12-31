"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerExpired
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleEvent",
        "event": "scenario trigger expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger expired event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger expired event"
    }
