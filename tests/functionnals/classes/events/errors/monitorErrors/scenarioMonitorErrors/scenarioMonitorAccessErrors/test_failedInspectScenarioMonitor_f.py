"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.failedInspectScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectScenarioMonitor
    target = ScenarioMonitorTarget()
