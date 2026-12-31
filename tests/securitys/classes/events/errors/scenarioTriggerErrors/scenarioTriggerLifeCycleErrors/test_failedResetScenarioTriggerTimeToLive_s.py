"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedResetScenarioTriggerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetScenarioTriggerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetScenarioTriggerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetScenarioTriggerTimeToLive
    target = ScenarioTriggerTarget()
