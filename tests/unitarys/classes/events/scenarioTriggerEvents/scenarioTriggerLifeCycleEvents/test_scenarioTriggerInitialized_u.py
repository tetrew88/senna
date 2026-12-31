"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerInitialized
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleEvent",
        "event": "scenario trigger initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger initialized event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger initialized event"
    }
