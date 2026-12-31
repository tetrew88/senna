"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioConditionRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionRemoved
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioConditionName": "",
        "scenarioOperation": "removeCondition",
        "eventType": "scenarioOperationEvent",
        "event": "scenario condition removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition removed event",
        "classDescription": "class contained all basic information/functinality of a scenario condition removed event"
    }
