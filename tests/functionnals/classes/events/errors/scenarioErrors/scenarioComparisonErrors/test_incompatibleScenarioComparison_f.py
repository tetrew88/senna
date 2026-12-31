"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.incompatibleScenarioComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleScenarioComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleScenarioComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleScenarioComparison
    target = ScenarioTarget()
