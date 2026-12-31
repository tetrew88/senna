"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedInitializeScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedInitializeMonitor, ScenarioMonitorLifeCycleError)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleError",
        "event": "failed initialize scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize scenario monitor error"
    }
