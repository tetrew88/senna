"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedStartScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedStartMonitor, ScenarioMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "scenarioMonitorOperationError",
        "event": "failed start scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start scenario monitor error"
    }
