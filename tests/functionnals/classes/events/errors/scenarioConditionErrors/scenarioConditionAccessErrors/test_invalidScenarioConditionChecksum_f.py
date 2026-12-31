"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.invalidScenarioConditionChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidScenarioConditionChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidScenarioConditionChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidScenarioConditionChecksum
    target = ScenarioConditionTarget()
