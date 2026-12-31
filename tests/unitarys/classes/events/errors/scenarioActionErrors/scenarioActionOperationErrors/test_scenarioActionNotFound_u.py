"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.scenarioActionNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionNotFound
    target = ScenarioActionTarget()
    mothers = (ScenarioActionOperationError,)
    defaultValues = {
        "scenarioActionOperation": "search",
        "eventType": "scenarioActionOperationError",
        "event": "scenario action not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of scenario action not found error",
        "classDescription": "class contained all basic information/functinality of a scenario action not found error"
    }
