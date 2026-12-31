"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionActiveError
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioConditionStateError",
        "event": "scenario condition active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario condition active error",
        "classDescription": "class contained all basic information/functinality of a scenario condition active error"
    }
