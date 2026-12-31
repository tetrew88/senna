"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerError
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerEvent, ClassError)
    defaultValues = {
        "eventType": "scenarioTriggerError",
        "event": "scenario trigger error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger error",
        "classDescription": "class contained all basic information/functinality of all scenario trigger error of the core"
    }
