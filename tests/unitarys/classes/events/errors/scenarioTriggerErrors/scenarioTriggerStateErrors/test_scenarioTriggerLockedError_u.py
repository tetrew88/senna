"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerLockedError
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioTriggerStateError",
        "event": "scenario trigger locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of scenario trigger locked error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger locked error"
    }
