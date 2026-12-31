"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedCloneScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneScenarioTrigger
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleError",
        "event": "failed clone scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed clone scenario trigger error"
    }
