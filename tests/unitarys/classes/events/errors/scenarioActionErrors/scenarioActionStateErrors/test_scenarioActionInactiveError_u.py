"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionInactiveError
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioActionStateError",
        "event": "scenario action inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario action inactive error",
        "classDescription": "class contained all basic information/functinality of a scenario action inactive error"
    }
