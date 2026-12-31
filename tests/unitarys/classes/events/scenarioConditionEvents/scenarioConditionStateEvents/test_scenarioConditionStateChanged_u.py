"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionStateChanged
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioConditionStateEvent",
        "event": "scenario condition state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition state changed event",
        "classDescription": "class contained all basic information/functinality of a scenario condition state changed event"
    }
