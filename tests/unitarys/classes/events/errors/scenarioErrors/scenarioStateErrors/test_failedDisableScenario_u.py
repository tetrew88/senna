"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedDisableScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableScenario
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioStateError",
        "event": "failed disable scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable scenario error",
        "classDescription": "class contained all basic information/functinality of a failed disable scenario error"
    }
