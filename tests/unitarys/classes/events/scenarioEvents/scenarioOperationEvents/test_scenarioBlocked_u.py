"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioBlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioBlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioBlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioBlocked
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioDuration": 0.0,
        "scenarioOperation": "watch",
        "eventType": "scenarioOperationEvent",
        "event": "scenario blocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario blocked event",
        "classDescription": "class contained all basic information/functinality of a scenario blocked event"
    }
