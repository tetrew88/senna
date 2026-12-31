"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioConditionAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionAdded
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioConditionName": "",
        "scenarioOperation": "addCondition",
        "eventType": "scenarioOperationEvent",
        "event": "scenario condition added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition added event",
        "classDescription": "class contained all basic information/functinality of a scenario condition added event"
    }
