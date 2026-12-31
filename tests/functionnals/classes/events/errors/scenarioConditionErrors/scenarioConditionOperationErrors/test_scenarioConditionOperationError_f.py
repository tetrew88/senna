"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.scenarioConditionOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionOperationError
    target = ScenarioConditionTarget()
