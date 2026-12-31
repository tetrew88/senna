"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedDisableScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableScenarioTrigger
    target = ScenarioTriggerTarget()
