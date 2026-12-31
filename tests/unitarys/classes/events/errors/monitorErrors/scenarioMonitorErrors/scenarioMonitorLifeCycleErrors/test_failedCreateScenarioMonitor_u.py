"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedCreateScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedCreateMonitor, ScenarioMonitorLifeCycleError)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleError",
        "event": "failed create scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create scenario monitor error"
    }
