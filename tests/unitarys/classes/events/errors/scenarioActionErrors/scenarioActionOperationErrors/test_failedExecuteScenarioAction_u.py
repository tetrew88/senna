"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.failedExecuteScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedExecuteScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedExecuteScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedExecuteScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionOperationError,)
    defaultValues = {
        "scenarioActionOperation": "execute",
        "eventType": "scenarioActionOperationError",
        "event": "failed execute scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed execute scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed execute scenario action error"
    }
