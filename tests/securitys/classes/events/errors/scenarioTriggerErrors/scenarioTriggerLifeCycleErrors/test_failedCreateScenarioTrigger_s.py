"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedCreateScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateScenarioTrigger
    target = ScenarioTriggerTarget()
