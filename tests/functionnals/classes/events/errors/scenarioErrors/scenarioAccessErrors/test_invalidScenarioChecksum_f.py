"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.invalidScenarioChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidScenarioChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidScenarioChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidScenarioChecksum
    target = ScenarioTarget()
