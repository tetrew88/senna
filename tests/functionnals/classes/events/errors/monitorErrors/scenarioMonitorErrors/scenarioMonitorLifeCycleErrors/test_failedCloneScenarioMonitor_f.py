"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedCloneScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneScenarioMonitor
    target = ScenarioMonitorTarget()
