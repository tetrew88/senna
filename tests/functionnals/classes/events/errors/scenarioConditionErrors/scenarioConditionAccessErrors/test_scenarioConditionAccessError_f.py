"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.scenarioConditionAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionAccessError
    target = ScenarioConditionTarget()
