"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedChangeScenarioConditionState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioConditionState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioConditionState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioConditionState
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioConditionStateError",
        "event": "failed change scenario condition state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario condition state error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario condition state error"
    }
