"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedUpdateScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleError",
        "event": "failed update scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario trigger error"
    }
