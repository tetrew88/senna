"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionLockedError
    target = ScenarioConditionTarget()
