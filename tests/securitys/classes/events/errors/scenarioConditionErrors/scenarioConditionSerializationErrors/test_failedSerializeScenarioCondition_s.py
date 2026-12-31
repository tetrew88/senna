"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionSerializationErrors.failedSerializeScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeScenarioCondition
    target = ScenarioConditionTarget()
