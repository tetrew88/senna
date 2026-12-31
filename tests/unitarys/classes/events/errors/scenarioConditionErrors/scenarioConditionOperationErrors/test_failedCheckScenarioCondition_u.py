"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.failedCheckScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionOperationError,)
    defaultValues = {
        "scenarioConditionOperation": "check",
        "eventType": "scenarioConditionOperationError",
        "event": "failed check scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario condition error"
    }
