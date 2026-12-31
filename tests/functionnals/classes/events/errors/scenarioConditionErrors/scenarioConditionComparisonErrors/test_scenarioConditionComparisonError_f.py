"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.scenarioConditionComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionComparisonError
    target = ScenarioConditionTarget()
