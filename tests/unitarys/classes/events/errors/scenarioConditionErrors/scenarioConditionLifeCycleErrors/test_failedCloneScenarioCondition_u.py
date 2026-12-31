"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedCloneScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleError",
        "event": "failed clone scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed clone scenario condition error"
    }
