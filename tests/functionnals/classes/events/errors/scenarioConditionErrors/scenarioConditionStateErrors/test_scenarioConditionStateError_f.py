"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionStateError
    target = ScenarioConditionTarget()
