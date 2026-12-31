"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.scenarioActionOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionOperationError
    target = ScenarioActionTarget()
    mothers = (ScenarioActionOperationEvent, ScenarioActionError)
    defaultValues = {
        "scenarioActionOperation": "",
        "eventType": "scenarioActionOperationError",
        "event": "scenario action operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action operation error",
        "classDescription": "class contained all basic information/functinality of all scenario action operation error of the core"
    }
