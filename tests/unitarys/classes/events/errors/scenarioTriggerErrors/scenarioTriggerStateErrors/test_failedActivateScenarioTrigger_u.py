"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedActivateScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioTriggerStateError",
        "event": "failed activate scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed activate scenario trigger error"
    }
