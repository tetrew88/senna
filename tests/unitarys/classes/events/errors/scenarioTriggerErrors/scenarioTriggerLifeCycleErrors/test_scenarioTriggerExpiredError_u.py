"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.scenarioTriggerExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerExpiredError
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleError",
        "event": "scenario trigger expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of scenario trigger expired error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger expired error"
    }
