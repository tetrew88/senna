"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioFailedRepeatedly import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioFailedRepeatedly_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioFailedRepeatedly

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioFailedRepeatedly
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioFailuresCount": 0,
        "scenarioOperation": "watch",
        "eventType": "scenarioOperationEvent",
        "event": "scenario failed repeatedly",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario failed repeatedly event",
        "classDescription": "class contained all basic information/functinality of a scenario failed repeatedly event"
    }
