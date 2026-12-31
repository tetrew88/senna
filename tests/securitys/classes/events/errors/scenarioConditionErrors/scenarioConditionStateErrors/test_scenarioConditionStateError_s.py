"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionStateError
    target = ScenarioConditionTarget()
