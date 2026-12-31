"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedChangeScenarioTriggerState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioTriggerState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioTriggerState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioTriggerState
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioTriggerStateError",
        "event": "failed change scenario trigger state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario trigger state error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario trigger state error"
    }
