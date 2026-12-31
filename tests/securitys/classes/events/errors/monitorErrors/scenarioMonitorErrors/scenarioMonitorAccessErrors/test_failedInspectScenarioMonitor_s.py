"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.failedInspectScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectScenarioMonitor
    target = ScenarioMonitorTarget()
