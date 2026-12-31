"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.scenarioActionComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionComparisonError
    target = ScenarioActionTarget()
