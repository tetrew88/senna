"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.failedCheckScenarioMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioMonitorEquality
    target = ScenarioMonitorTarget()
