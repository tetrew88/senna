"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionActiveError
    target = ScenarioConditionTarget()
