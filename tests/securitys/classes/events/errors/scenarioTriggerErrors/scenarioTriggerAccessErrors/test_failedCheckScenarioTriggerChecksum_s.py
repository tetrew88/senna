"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.failedCheckScenarioTriggerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioTriggerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioTriggerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioTriggerChecksum
    target = ScenarioTriggerTarget()
