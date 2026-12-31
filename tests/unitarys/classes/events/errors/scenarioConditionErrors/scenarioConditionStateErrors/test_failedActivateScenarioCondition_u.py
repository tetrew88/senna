"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedActivateScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateScenarioCondition
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioConditionStateError",
        "event": "failed activate scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed activate scenario condition error"
    }
