"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedUnlockScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioActionStateError",
        "event": "failed unlock scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed unlock scenario action error"
    }
