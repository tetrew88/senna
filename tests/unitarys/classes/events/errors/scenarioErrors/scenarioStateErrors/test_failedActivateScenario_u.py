"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedActivateScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateScenario
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioStateError",
        "event": "failed activate scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate scenario error",
        "classDescription": "class contained all basic information/functinality of a failed activate scenario error"
    }
