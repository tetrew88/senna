"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedCheckScenarioConditionConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioConditionConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioConditionConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioConditionConformity
    target = ScenarioConditionTarget()
