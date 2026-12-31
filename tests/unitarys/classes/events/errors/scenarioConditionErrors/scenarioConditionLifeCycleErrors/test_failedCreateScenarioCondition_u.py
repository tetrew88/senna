"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedCreateScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleError",
        "event": "failed create scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed create scenario condition error"
    }
