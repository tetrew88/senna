"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedInitializeScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleError",
        "event": "failed initialize scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed initialize scenario trigger error"
    }
