"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionUnlocked
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioConditionStateEvent",
        "event": "scenario condition unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition unlocked event",
        "classDescription": "class contained all basic information/functinality of a scenario condition unlocked event"
    }
