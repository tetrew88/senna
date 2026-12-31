"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedResetScenarioConditionTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetScenarioConditionTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetScenarioConditionTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetScenarioConditionTimeToLive
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleError",
        "event": "failed reset scenario condition time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset scenario condition time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset scenario condition time to live error"
    }
