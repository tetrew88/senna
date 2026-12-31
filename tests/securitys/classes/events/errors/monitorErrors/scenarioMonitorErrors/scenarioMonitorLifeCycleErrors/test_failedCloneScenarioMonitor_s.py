"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedCloneScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneScenarioMonitor
    target = ScenarioMonitorTarget()
