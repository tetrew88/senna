"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedCloneScenarioMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneScenarioMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneScenarioMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneScenarioMonitor
    target = ScenarioMonitorTarget()
    mothers = (FailedCloneMonitor, ScenarioMonitorLifeCycleError)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleError",
        "event": "failed clone scenario monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone scenario monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone scenario monitor error"
    }
