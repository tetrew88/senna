"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.scenarioActionLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionLifeCycleError
    target = ScenarioActionTarget()
    mothers = (ClassLifeCycleError, ScenarioActionError)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleError",
        "event": "scenario action life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario action life cycle error",
        "classDescription": "class contained all basic information/functinality of all scenario action life cycle error of the core"
    }
