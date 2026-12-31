"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.scenarioOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioOperationError
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent, ScenarioError)
    defaultValues = {
        "scenarioOperation": "",
        "eventType": "scenarioOperationError",
        "event": "scenario operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario operation error",
        "classDescription": "class contained all basic information/functinality of all scenario operation error of the core"
    }
