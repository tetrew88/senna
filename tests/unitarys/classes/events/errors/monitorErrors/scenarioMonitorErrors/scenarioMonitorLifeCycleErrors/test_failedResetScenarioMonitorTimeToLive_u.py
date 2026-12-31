"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedResetScenarioMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetScenarioMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetScenarioMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetScenarioMonitorTimeToLive
    target = ScenarioMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, ScenarioMonitorLifeCycleError)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleError",
        "event": "failed reset scenario monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset scenario monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset scenario monitor time to live error"
    }
