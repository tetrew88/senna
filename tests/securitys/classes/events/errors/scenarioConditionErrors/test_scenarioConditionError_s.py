"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionError
    target = ScenarioConditionTarget()
