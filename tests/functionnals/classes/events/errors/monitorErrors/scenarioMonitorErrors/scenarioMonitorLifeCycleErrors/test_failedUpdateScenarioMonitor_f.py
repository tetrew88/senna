"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedUpdateScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioMonitor
    target = ScenarioMonitorTarget()
