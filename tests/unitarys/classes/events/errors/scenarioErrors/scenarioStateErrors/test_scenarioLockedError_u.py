"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioLockedError
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioStateError",
        "event": "scenario locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of scenario locked error",
        "classDescription": "class contained all basic information/functinality of a scenario locked error"
    }
