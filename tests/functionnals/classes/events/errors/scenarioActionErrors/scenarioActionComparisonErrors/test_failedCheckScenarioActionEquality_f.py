"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.failedCheckScenarioActionEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioActionEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioActionEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioActionEquality
    target = ScenarioActionTarget()
