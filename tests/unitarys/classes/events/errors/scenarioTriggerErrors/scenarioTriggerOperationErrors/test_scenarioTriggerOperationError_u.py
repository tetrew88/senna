"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.scenarioTriggerOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerOperationError
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerOperationEvent, ScenarioTriggerError)
    defaultValues = {
        "scenarioTriggerOperation": "",
        "eventType": "scenarioTriggerOperationError",
        "event": "scenario trigger operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger operation error",
        "classDescription": "class contained all basic information/functinality of all scenario trigger operation error of the core"
    }
