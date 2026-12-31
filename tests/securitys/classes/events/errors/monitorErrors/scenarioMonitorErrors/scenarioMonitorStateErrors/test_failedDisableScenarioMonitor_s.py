"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedDisableScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableScenarioMonitor
    target = ScenarioMonitorTarget()
