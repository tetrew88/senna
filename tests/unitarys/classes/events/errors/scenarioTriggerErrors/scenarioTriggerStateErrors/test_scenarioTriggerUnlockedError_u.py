"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerUnlockedError
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioTriggerStateError",
        "event": "scenario trigger unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario trigger unlocked error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger unlocked error"
    }
