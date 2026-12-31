"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedUnlockScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioConditionStateError",
        "event": "failed unlock scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed unlock scenario condition error"
    }
