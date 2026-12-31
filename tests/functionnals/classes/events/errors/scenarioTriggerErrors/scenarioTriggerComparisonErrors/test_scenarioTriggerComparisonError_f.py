"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.scenarioTriggerComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerComparisonError
    target = ScenarioTriggerTarget()
