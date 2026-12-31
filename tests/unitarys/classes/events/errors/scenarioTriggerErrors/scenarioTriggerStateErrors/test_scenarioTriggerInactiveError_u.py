"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerInactiveError
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioTriggerStateError",
        "event": "scenario trigger inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario trigger inactive error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger inactive error"
    }
