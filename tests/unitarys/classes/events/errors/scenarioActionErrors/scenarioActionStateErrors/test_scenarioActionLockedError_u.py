"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionLockedError
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioActionStateError",
        "event": "scenario action locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of scenario action locked error",
        "classDescription": "class contained all basic information/functinality of a scenario action locked error"
    }
