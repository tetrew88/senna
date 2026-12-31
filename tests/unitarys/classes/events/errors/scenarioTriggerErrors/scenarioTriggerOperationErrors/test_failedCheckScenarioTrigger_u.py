"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.failedCheckScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerOperationError,)
    defaultValues = {
        "scenarioTriggerOperation": "check",
        "eventType": "scenarioTriggerOperationError",
        "event": "failed check scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario trigger error"
    }
