"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.invalidScenarioActionChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidScenarioActionChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidScenarioActionChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidScenarioActionChecksum
    target = ScenarioActionTarget()
