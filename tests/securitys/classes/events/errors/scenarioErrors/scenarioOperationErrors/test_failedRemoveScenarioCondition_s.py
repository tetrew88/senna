"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveScenarioCondition
    target = ScenarioTarget()
