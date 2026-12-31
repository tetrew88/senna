"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioExpired
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioLifeCycleEvent",
        "event": "scenario expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario expired event",
        "classDescription": "class contained all basic information/functinality of a scenario expired event"
    }
