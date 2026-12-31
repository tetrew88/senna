"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.scenarioComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioComparisonError
    target = ScenarioTarget()
