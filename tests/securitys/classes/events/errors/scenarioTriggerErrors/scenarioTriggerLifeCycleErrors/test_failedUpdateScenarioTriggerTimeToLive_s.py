"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedUpdateScenarioTriggerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioTriggerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioTriggerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioTriggerTimeToLive
    target = ScenarioTriggerTarget()
