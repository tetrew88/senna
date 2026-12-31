"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionUnlockedError
    target = ScenarioConditionTarget()
