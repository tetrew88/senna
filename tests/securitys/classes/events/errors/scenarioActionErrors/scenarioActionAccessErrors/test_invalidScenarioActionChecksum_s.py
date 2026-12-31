"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.invalidScenarioActionChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidScenarioActionChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidScenarioActionChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidScenarioActionChecksum
    target = ScenarioActionTarget()
