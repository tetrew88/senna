"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedUnlockScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockScenarioTrigger
    target = ScenarioTriggerTarget()
