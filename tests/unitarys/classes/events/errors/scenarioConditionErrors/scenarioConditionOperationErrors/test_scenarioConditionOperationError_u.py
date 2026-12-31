"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.scenarioConditionOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionOperationError
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionOperationEvent, ScenarioConditionError)
    defaultValues = {
        "scenarioConditionOperation": "",
        "eventType": "scenarioConditionOperationError",
        "event": "scenario condition operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition operation error",
        "classDescription": "class contained all basic information/functinality of all scenario condition operation error of the core"
    }
