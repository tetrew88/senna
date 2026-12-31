"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedResetScenarioActionTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetScenarioActionTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetScenarioActionTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetScenarioActionTimeToLive
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleError",
        "event": "failed reset scenario action time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset scenario action time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset scenario action time to live error"
    }
