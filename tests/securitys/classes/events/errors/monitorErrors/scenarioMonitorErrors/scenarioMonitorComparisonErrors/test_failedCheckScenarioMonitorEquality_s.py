"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.failedCheckScenarioMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioMonitorEquality
    target = ScenarioMonitorTarget()
