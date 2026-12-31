"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionInactiveError
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioConditionStateError",
        "event": "scenario condition inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario condition inactive error",
        "classDescription": "class contained all basic information/functinality of a scenario condition inactive error"
    }
