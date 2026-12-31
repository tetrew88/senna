"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedActivateScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioActionStateError",
        "event": "failed activate scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed activate scenario action error"
    }
