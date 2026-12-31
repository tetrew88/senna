"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedChangeScenarioActionState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioActionState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioActionState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioActionState
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioActionStateError",
        "event": "failed change scenario action state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario action state error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario action state error"
    }
