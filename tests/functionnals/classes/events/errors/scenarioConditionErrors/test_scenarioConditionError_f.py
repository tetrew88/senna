"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionError
    target = ScenarioConditionTarget()
