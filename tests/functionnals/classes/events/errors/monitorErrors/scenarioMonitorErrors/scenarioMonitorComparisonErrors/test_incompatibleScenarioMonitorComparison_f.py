"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorComparisonErrors.incompatibleScenarioMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleScenarioMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleScenarioMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleScenarioMonitorComparison
    target = ScenarioMonitorTarget()
