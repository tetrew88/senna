"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioUnlockedError
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioStateError",
        "event": "scenario unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario unlocked error",
        "classDescription": "class contained all basic information/functinality of a scenario unlocked error"
    }
