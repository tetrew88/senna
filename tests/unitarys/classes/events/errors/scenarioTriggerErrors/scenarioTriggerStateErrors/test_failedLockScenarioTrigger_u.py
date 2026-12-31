"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedLockScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioTriggerStateError",
        "event": "failed lock scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed lock scenario trigger error"
    }
