"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioInactiveError
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioStateError",
        "event": "scenario inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario inactive error",
        "classDescription": "class contained all basic information/functinality of a scenario inactive error"
    }
