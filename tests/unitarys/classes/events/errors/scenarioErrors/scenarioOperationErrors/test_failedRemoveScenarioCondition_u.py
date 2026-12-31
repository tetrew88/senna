"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveScenarioCondition
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "removeCondition",
        "eventType": "scenarioOperationError",
        "event": "failed remove scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed remove scenario condition error"
    }
