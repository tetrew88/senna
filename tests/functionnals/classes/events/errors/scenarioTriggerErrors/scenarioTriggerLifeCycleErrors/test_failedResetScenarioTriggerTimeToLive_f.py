"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedResetScenarioTriggerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetScenarioTriggerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetScenarioTriggerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetScenarioTriggerTimeToLive
    target = ScenarioTriggerTarget()
