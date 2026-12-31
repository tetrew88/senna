"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioStarted
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioOperation": "start",
        "eventType": "scenarioOperationEvent",
        "event": "scenario started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario started event",
        "classDescription": "class contained all basic information/functinality of a scenario started event"
    }
