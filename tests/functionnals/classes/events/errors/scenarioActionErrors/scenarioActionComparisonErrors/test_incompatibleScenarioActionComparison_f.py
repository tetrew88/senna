"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.incompatibleScenarioActionComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleScenarioActionComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleScenarioActionComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleScenarioActionComparison
    target = ScenarioActionTarget()
