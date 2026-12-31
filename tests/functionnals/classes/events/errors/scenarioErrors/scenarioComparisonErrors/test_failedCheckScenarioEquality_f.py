"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.failedCheckScenarioEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioEquality
    target = ScenarioTarget()
