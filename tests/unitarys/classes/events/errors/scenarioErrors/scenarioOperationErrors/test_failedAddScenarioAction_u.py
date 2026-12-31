"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddScenarioAction
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "addAction",
        "eventType": "scenarioOperationError",
        "event": "failed add scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed add scenario action error"
    }
