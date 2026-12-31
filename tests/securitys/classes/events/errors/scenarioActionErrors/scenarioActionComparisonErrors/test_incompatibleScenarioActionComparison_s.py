"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.incompatibleScenarioActionComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleScenarioActionComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleScenarioActionComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleScenarioActionComparison
    target = ScenarioActionTarget()
