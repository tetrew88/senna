"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedInitializeScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleError",
        "event": "failed initialize scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed initialize scenario condition error"
    }
