"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedLockScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockScenarioTrigger
    target = ScenarioTriggerTarget()
