"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.scenarioConditionOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionOperationError
    target = ScenarioConditionTarget()
