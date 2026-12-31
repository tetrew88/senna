"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedLockScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioConditionStateError",
        "event": "failed lock scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed lock scenario condition error"
    }
