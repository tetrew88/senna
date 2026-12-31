"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.incompatibleScenarioConditionComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleScenarioConditionComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleScenarioConditionComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleScenarioConditionComparison
    target = ScenarioConditionTarget()
