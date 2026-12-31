"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionUnlockedError
    target = ScenarioConditionTarget()
