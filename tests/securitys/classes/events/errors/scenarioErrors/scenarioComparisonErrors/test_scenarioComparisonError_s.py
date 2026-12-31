"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.scenarioComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioComparisonError
    target = ScenarioTarget()
