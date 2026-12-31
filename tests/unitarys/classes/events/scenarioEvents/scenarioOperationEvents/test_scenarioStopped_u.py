"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioStopped
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioOperation": "stop",
        "eventType": "scenarioOperationEvent",
        "event": "scenario stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario stopped event",
        "classDescription": "class contained all basic information/functinality of a scenario stopped event"
    }
