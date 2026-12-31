"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedChangeScenarioConditionPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioConditionPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioConditionPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioConditionPriority
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioConditionStateError",
        "event": "failed change scenario condition priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario condition priority error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario condition priority error"
    }
