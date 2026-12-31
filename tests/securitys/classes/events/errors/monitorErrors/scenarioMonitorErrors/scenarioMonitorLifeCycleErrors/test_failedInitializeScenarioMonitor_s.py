"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedInitializeScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeScenarioMonitor
    target = ScenarioMonitorTarget()
