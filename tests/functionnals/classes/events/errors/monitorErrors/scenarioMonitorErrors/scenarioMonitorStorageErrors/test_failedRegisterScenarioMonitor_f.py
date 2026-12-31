"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedRegisterScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterScenarioMonitor
    target = ScenarioMonitorTarget()
