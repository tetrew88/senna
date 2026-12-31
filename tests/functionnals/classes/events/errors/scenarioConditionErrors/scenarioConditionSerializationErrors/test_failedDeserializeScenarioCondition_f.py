"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionSerializationErrors.failedDeserializeScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeScenarioCondition
    target = ScenarioConditionTarget()
