"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionInitialized
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleEvent",
        "event": "scenario action initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action initialized event",
        "classDescription": "class contained all basic information/functinality of a scenario action initialized event"
    }
