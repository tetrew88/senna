"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActiveError
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioStateError",
        "event": "scenario active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario active error",
        "classDescription": "class contained all basic information/functinality of a scenario active error"
    }
