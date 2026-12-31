"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionUnlockedError
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioActionStateError",
        "event": "scenario action unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario action unlocked error",
        "classDescription": "class contained all basic information/functinality of a scenario action unlocked error"
    }
