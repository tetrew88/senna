"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.incompatibleScenarioComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleScenarioComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleScenarioComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleScenarioComparison
    target = ScenarioTarget()
