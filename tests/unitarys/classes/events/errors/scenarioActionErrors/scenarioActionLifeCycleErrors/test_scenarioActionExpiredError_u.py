"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.scenarioActionExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionExpiredError
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleError",
        "event": "scenario action expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of scenario action expired error",
        "classDescription": "class contained all basic information/functinality of a scenario action expired error"
    }
