"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.failedStartScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionOperationError,)
    defaultValues = {
        "scenarioActionOperation": "start",
        "eventType": "scenarioActionOperationError",
        "event": "failed start scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed start scenario action error"
    }
