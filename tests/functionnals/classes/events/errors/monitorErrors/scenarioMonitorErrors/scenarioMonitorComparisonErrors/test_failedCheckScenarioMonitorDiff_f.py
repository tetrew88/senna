"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.failedCheckScenarioMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioMonitorDiff
    target = ScenarioMonitorTarget()
