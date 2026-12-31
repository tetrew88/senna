"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioActionRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionRemoved
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioActionName": "",
        "scenarioOperation": "removeAction",
        "eventType": "scenarioOperationEvent",
        "event": "scenario action removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action removed event",
        "classDescription": "class contained all basic information/functinality of a scenario action removed event"
    }
