"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.scenarioConditionLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionLifeCycleError
    target = ScenarioConditionTarget()
