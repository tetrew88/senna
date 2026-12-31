"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionPriorityChanged
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioConditionStateEvent",
        "event": "scenario condition priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition priority changed event",
        "classDescription": "class contained all basic information/functinality of a scenario condition priority changed event"
    }
