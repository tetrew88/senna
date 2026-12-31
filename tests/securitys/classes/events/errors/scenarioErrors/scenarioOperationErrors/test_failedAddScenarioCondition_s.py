"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddScenarioCondition
    target = ScenarioTarget()
