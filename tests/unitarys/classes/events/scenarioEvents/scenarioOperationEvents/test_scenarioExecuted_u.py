"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioExecuted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioExecuted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioExecuted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioExecuted
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioDuration": 0.0,
        "scenarioOperation": "end",
        "eventType": "scenarioOperationEvent",
        "event": "scenario executed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario executed event",
        "classDescription": "class contained all basic information/functinality of a scenario executed event"
    }
