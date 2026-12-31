"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.invalidScenarioTriggerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidScenarioTriggerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidScenarioTriggerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidScenarioTriggerChecksum
    target = ScenarioTriggerTarget()
