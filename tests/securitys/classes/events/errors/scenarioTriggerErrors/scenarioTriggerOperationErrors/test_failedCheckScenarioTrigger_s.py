"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerOperationErrors.failedCheckScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioTrigger
    target = ScenarioTriggerTarget()
