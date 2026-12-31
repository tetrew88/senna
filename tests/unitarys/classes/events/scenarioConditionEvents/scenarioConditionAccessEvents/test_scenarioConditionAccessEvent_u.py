"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionAccessEvents.scenarioConditionAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionAccessEvent
    target = ScenarioConditionTarget()
    mothers = (ClassAccessEvent, ScenarioConditionEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioConditionAccessEvent",
        "event": "scenario condition access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition access event",
        "classDescription": "class contained all basic information/functinality of a scenario condition access event"
    }
