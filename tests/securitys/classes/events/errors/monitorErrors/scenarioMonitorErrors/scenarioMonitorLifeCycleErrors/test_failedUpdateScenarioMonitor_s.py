"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedUpdateScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioMonitor
    target = ScenarioMonitorTarget()
