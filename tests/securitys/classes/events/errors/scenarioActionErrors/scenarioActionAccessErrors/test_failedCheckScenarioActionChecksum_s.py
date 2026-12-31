"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.failedCheckScenarioActionChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioActionChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioActionChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioActionChecksum
    target = ScenarioActionTarget()
