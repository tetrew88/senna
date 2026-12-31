"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.failedCheckScenarioDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioDiff
    target = ScenarioTarget()
