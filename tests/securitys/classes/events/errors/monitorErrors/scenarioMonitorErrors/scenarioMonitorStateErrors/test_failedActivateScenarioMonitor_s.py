"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedActivateScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateScenarioMonitor
    target = ScenarioMonitorTarget()
