"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.failedInspectScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectScenarioCondition
    target = ScenarioConditionTarget()
