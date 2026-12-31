"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionOperationEvents.scenarioConditionNotFulfilled import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionNotFulfilled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionNotFulfilled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionNotFulfilled
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionOperationEvent,)
    defaultValues = {
        "scenarioConditionOperation": "check",
        "eventType": "scenarioConditionOperationEvent",
        "event": "scenario condition not fulfilled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition not fulfilled event",
        "classDescription": "class contained all basic information/functinality of a scenario condition not fulfilled event"
    }
