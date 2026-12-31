"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionAccessEvents.scenarioConditionInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionInspected
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioConditionAccessEvent",
        "event": "scenario condition inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition inspected event",
        "classDescription": "class contained all basic information/functinality of a scenario condition inspected event"
    }
