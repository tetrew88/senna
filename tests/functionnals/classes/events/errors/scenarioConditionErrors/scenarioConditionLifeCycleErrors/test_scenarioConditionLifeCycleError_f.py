"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.scenarioConditionLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionLifeCycleError
    target = ScenarioConditionTarget()
