"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioRecovered import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioRecovered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioRecovered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioRecovered
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioProblem": "",
        "scenarioOperation": "watch",
        "eventType": "scenarioOperationEvent",
        "event": "scenario recovered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario recovered event",
        "classDescription": "class contained all basic information/functinality of a scenario recovered event"
    }
