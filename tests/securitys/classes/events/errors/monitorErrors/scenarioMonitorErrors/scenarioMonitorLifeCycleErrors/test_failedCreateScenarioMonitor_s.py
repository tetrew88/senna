"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedCreateScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateScenarioMonitor
    target = ScenarioMonitorTarget()
