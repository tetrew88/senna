"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedSaveScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveScenarioMonitor
    target = ScenarioMonitorTarget()
