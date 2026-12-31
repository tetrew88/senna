"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionUnlockedError
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioConditionStateError",
        "event": "scenario condition unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario condition unlocked error",
        "classDescription": "class contained all basic information/functinality of a scenario condition unlocked error"
    }
