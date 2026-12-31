"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.failedCheckScenarioConditionChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioConditionChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioConditionChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioConditionChecksum
    target = ScenarioConditionTarget()
