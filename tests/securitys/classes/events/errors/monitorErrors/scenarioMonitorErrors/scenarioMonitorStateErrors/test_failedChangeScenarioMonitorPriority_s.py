"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedChangeScenarioMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioMonitorPriority
    target = ScenarioMonitorTarget()
