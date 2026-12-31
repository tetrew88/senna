"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedInitializeScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeScenarioMonitor
    target = ScenarioMonitorTarget()
