"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.scenarioTriggerComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerComparisonError
    target = ScenarioTriggerTarget()
