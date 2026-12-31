"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.scenarioConditionNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionNotFound
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionOperationError,)
    defaultValues = {
        "scenarioConditionOperation": "search",
        "eventType": "scenarioConditionOperationError",
        "event": "scenario condition not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of scenario condition not found error",
        "classDescription": "class contained all basic information/functinality of a scenario condition not found error"
    }
