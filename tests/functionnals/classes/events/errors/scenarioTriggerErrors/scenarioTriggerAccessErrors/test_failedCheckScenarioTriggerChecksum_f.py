"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.failedCheckScenarioTriggerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioTriggerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioTriggerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioTriggerChecksum
    target = ScenarioTriggerTarget()
