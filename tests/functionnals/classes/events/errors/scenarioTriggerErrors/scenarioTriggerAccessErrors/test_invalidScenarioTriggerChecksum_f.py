"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.invalidScenarioTriggerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidScenarioTriggerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidScenarioTriggerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidScenarioTriggerChecksum
    target = ScenarioTriggerTarget()
