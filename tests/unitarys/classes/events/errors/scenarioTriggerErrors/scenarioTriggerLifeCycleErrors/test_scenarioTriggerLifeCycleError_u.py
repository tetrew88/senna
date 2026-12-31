"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.scenarioTriggerLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerLifeCycleError
    target = ScenarioTriggerTarget()
    mothers = (ClassLifeCycleError, ScenarioTriggerError)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleError",
        "event": "scenario trigger life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario trigger life cycle error",
        "classDescription": "class contained all basic information/functinality of all scenario trigger life cycle error of the core"
    }
