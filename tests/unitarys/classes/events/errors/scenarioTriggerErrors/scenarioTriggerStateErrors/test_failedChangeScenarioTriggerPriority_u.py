"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedChangeScenarioTriggerPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioTriggerPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioTriggerPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioTriggerPriority
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioTriggerStateError",
        "event": "failed change scenario trigger priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario trigger priority error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario trigger priority error"
    }
