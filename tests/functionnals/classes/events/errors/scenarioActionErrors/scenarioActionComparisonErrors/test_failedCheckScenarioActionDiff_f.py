"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.failedCheckScenarioActionDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioActionDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioActionDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioActionDiff
    target = ScenarioActionTarget()
