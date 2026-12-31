"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedUnlockScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockScenario
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioStateError",
        "event": "failed unlock scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock scenario error",
        "classDescription": "class contained all basic information/functinality of a failed unlock scenario error"
    }
