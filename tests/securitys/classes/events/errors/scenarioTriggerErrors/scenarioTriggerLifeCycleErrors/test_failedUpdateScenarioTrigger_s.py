"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedUpdateScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioTrigger
    target = ScenarioTriggerTarget()
