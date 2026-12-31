"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedChangeScenarioTriggerState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioTriggerState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioTriggerState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioTriggerState
    target = ScenarioTriggerTarget()
