"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedUpdateScenarioTriggerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioTriggerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioTriggerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioTriggerTimeToLive
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleError",
        "event": "failed update scenario trigger time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario trigger time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario trigger time to live error"
    }
