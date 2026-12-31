"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.scenarioNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioNotFound
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "search",
        "eventType": "scenarioOperationError",
        "event": "scenario not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of scenario not found error",
        "classDescription": "class contained all basic information/functinality of a scenario not found error"
    }
