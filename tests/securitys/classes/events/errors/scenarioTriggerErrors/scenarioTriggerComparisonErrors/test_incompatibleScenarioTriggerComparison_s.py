"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.incompatibleScenarioTriggerComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleScenarioTriggerComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleScenarioTriggerComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleScenarioTriggerComparison
    target = ScenarioTriggerTarget()
