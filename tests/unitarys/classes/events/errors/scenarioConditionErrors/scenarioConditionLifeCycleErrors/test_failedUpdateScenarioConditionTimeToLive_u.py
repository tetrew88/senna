"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedUpdateScenarioConditionTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioConditionTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioConditionTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioConditionTimeToLive
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioConditionLifeCycleError",
        "event": "failed update scenario condition time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario condition time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario condition time to live error"
    }
