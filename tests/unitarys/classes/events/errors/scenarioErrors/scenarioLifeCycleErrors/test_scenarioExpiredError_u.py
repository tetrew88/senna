"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.scenarioExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioExpiredError
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioLifeCycleError",
        "event": "scenario expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of scenario expired error",
        "classDescription": "class contained all basic information/functinality of a scenario expired error"
    }
