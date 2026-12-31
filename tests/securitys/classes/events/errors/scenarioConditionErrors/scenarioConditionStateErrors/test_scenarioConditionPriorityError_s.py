"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionPriorityError
    target = ScenarioConditionTarget()
