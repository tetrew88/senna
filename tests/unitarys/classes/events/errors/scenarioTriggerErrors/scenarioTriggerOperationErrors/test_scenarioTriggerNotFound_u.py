"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.scenarioTriggerNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerNotFound
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerOperationError,)
    defaultValues = {
        "scenarioTriggerOperation": "search",
        "eventType": "scenarioTriggerOperationError",
        "event": "scenario trigger not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of scenario trigger not found error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger not found error"
    }
