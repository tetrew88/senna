"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedDisableScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableScenarioMonitor
    target = ScenarioMonitorTarget()
