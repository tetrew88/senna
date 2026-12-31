"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedCloneScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneScenarioTrigger
    target = ScenarioTriggerTarget()
