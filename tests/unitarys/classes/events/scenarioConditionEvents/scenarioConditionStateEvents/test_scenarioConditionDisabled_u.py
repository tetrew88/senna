"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionDisabled
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioConditionStateEvent",
        "event": "scenario condition disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition disabled event",
        "classDescription": "class contained all basic information/functinality of a scenario condition disabled event"
    }
