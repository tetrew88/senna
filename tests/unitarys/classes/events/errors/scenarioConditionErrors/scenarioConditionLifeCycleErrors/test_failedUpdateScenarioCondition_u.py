"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedUpdateScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleError",
        "event": "failed update scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario condition error"
    }
