"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionOperationEvents.scenarioConditionOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionOperationEvent
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionEvent,)
    defaultValues = {
        "scenarioConditionOperation": "",
        "eventType": "scenarioConditionOperationEvent",
        "event": "scenario condition operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition operation event",
        "classDescription": "class contained all basic information/functinality of all scenario condition operation event of the core"
    }
