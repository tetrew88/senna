"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionLocked
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioConditionStateEvent",
        "event": "scenario condition locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition locked event",
        "classDescription": "class contained all basic information/functinality of a scenario condition locked event"
    }
