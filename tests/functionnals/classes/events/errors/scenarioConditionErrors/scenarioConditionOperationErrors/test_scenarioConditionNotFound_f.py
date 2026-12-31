"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.scenarioConditionNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionNotFound
    target = ScenarioConditionTarget()
