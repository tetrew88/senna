"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionExpired
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleEvent",
        "event": "scenario action expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action expired event",
        "classDescription": "class contained all basic information/functinality of a scenario action expired event"
    }
