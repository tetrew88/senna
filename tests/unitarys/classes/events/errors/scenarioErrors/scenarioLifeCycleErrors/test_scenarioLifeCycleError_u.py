"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.scenarioLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioLifeCycleError
    target = ScenarioTarget()
    mothers = (ClassLifeCycleError, ScenarioError)
    defaultValues = {
        "eventType": "scenarioLifeCycleError",
        "event": "scenario life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario life cycle error",
        "classDescription": "class contained all basic information/functinality of all scenario life cycle error of the core"
    }
