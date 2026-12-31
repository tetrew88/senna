"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedChangeScenarioState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioState
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioStateError",
        "event": "failed change scenario state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario state error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario state error"
    }
