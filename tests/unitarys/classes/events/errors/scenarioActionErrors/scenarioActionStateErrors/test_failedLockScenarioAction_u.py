"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedLockScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioActionStateError",
        "event": "failed lock scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed lock scenario action error"
    }
