"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionEvent
    target = ScenarioConditionTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "scenarioConditionEvent",
        "event": "scenario condition event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition event",
        "classDescription": "class contained all basic information/functinality of all scenario condition event of the core"
    }
