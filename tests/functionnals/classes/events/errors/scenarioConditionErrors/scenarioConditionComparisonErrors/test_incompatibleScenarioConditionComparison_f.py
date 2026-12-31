"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.incompatibleScenarioConditionComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleScenarioConditionComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleScenarioConditionComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleScenarioConditionComparison
    target = ScenarioConditionTarget()
