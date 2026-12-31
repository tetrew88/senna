"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.incompatibleScenarioMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleScenarioMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleScenarioMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleScenarioMonitorComparison
    target = ScenarioMonitorTarget()
