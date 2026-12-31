"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.invalidScenarioChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidScenarioChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidScenarioChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidScenarioChecksum
    target = ScenarioTarget()
