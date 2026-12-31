"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioCondition import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddScenarioCondition_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddScenarioCondition

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddScenarioCondition
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "addCondition",
        "eventType": "scenarioOperationError",
        "event": "failed add scenario condition",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add scenario condition error",
        "classDescription": "class contained all basic information/functinality of a failed add scenario condition error"
    }
