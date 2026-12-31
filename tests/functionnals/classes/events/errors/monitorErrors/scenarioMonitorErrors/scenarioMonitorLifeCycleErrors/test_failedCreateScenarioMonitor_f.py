"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedCreateScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateScenarioMonitor
    target = ScenarioMonitorTarget()
