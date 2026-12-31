"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedCheckScenarioConditionConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioConditionConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioConditionConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioConditionConformity
    target = ScenarioConditionTarget()
