"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionPriorityError
    target = ScenarioConditionTarget()
