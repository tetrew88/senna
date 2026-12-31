"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedStopScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedStopMonitor, ScenarioMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "scenarioMonitorOperationError",
        "event": "failed stop scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop scenario monitor error"
    }
