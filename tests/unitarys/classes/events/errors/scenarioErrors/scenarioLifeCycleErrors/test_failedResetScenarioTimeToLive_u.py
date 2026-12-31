"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedResetScenarioTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetScenarioTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetScenarioTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetScenarioTimeToLive
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioLifeCycleError",
        "event": "failed reset scenario time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset scenario time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset scenario time to live error"
    }
