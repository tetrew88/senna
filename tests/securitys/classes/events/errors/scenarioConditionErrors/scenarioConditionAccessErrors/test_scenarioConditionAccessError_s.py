"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.scenarioConditionAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionAccessError
    target = ScenarioConditionTarget()
