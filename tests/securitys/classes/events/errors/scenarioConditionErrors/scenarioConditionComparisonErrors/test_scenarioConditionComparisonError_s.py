"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.scenarioConditionComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionComparisonError
    target = ScenarioConditionTarget()
