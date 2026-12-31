"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedLockScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockScenarioTrigger
    target = ScenarioTriggerTarget()
