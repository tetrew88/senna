"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.incompatibleScenarioTriggerComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleScenarioTriggerComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleScenarioTriggerComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleScenarioTriggerComparison
    target = ScenarioTriggerTarget()
