"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.scenarioConditionAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionAccessDenied
    target = ScenarioConditionTarget()
