"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionSerializationErrors.scenarioConditionSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionSerializationError
    target = ScenarioConditionTarget()
