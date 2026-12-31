"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionActiveError
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioActionStateError",
        "event": "scenario action active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario action active error",
        "classDescription": "class contained all basic information/functinality of a scenario action active error"
    }
