"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedResetScenarioTriggerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetScenarioTriggerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetScenarioTriggerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetScenarioTriggerTimeToLive
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleError",
        "event": "failed reset scenario trigger time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset scenario trigger time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset scenario trigger time to live error"
    }
