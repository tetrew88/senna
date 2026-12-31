"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.scenarioConditionExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionExpiredError
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleError",
        "event": "scenario condition expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of scenario condition expired error",
        "classDescription": "class contained all basic information/functinality of a scenario condition expired error"
    }
