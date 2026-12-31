"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioInitialized
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioLifeCycleEvent",
        "event": "scenario initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario initialized event",
        "classDescription": "class contained all basic information/functinality of a scenario initialized event"
    }
