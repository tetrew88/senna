"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedDisableScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioActionStateError",
        "event": "failed disable scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed disable scenario action error"
    }
