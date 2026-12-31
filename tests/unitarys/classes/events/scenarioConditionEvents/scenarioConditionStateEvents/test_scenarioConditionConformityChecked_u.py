"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionConformityChecked
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioConditionStateEvent",
        "event": "scenario condition conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition conformity checked event",
        "classDescription": "class contained all basic information/functinality of a scenario condition conformity checked event"
    }
