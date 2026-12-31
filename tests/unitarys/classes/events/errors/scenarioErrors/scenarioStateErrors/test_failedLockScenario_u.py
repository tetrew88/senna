"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedLockScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockScenario
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioStateError",
        "event": "failed lock scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock scenario error",
        "classDescription": "class contained all basic information/functinality of a failed lock scenario error"
    }
