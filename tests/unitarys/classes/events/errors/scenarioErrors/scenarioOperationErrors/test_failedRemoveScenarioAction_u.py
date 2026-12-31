"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveScenarioAction
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "removeAction",
        "eventType": "scenarioOperationError",
        "event": "failed remove scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed remove scenario action error"
    }
