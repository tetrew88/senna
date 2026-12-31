"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedDisableScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioConditionStateError",
        "event": "failed disable scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed disable scenario condition error"
    }
