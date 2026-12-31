"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedInitializeScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeScenarioTrigger
    target = ScenarioTriggerTarget()
