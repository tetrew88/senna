"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedChangeScenarioTriggerState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioTriggerState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioTriggerState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioTriggerState
    target = ScenarioTriggerTarget()
