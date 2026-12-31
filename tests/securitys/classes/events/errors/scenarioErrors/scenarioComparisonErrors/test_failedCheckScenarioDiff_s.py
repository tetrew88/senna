"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.failedCheckScenarioDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioDiff
    target = ScenarioTarget()
