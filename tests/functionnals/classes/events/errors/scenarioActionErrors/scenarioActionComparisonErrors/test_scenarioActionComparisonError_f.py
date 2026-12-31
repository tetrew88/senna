"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.scenarioActionComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionComparisonError
    target = ScenarioActionTarget()
