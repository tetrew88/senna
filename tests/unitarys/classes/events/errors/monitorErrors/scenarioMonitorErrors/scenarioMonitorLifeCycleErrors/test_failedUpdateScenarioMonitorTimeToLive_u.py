"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedUpdateScenarioMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioMonitorTimeToLive
    target = ScenarioMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, ScenarioMonitorLifeCycleError)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleError",
        "event": "failed update scenario monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario monitor time to live error"
    }
