"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.failedCheckScenarioMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioMonitorDiff
    target = ScenarioMonitorTarget()
