"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedUpdateScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedUpdateMonitor, ScenarioMonitorLifeCycleError)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleError",
        "event": "failed update scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario monitor error"
    }
