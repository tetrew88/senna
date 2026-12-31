"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionSerializationErrors.failedSerializeScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeScenarioCondition
    target = ScenarioConditionTarget()
