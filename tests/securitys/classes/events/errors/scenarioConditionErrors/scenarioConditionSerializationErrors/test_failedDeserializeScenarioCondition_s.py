"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionSerializationErrors.failedDeserializeScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeScenarioCondition
    target = ScenarioConditionTarget()
