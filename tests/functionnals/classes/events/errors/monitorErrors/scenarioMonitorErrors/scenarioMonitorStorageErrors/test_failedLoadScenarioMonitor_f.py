"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedLoadScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadScenarioMonitor
    target = ScenarioMonitorTarget()
