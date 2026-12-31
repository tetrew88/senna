"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionActiveError
    target = ScenarioConditionTarget()
