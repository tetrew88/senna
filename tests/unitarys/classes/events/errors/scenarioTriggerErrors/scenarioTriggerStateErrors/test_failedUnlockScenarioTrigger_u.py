"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedUnlockScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioTriggerStateError",
        "event": "failed unlock scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed unlock scenario trigger error"
    }
