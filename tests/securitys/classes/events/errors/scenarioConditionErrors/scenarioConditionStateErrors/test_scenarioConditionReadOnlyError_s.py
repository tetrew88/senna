"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionReadOnlyError
    target = ScenarioConditionTarget()
