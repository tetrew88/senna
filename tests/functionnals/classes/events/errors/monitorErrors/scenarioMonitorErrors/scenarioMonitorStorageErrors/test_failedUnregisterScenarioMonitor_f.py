"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedUnregisterScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterScenarioMonitor
    target = ScenarioMonitorTarget()
