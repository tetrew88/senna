"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.failedInspectScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectScenarioCondition
    target = ScenarioConditionTarget()
