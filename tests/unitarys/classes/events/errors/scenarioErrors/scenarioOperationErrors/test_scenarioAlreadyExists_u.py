"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.scenarioAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioAlreadyExists
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "register",
        "eventType": "scenarioOperationError",
        "event": "scenario already exists",
        "eventCode": CODE_CONFLICT,
        "eventLevel": 2,
        "description": "instance of scenario already exists error",
        "classDescription": "class contained all basic information/functinality of a scenario already exists error"
    }
