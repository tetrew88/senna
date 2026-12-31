"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedCreateScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleError",
        "event": "failed create scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed create scenario trigger error"
    }
