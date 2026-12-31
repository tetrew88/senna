"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionInactiveError
    target = ScenarioConditionTarget()
