"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedDisableScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioTriggerStateError",
        "event": "failed disable scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed disable scenario trigger error"
    }
