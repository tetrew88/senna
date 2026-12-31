"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.scenarioConditionLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionLifeCycleError
    target = ScenarioConditionTarget()
    mothers = (ClassLifeCycleError, ScenarioConditionError)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleError",
        "event": "scenario condition life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario condition life cycle error",
        "classDescription": "class contained all basic information/functinality of all scenario condition life cycle error of the core"
    }
