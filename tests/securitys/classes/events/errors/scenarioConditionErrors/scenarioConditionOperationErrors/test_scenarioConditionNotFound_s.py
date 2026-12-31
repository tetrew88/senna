"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.scenarioConditionNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionNotFound
    target = ScenarioConditionTarget()
