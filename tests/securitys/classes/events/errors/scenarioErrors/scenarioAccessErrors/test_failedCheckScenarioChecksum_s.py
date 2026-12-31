"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.failedCheckScenarioChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioChecksum
    target = ScenarioTarget()
