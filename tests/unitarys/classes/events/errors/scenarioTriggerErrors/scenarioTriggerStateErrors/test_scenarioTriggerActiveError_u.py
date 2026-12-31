"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerActiveError
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioTriggerStateError",
        "event": "scenario trigger active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario trigger active error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger active error"
    }
