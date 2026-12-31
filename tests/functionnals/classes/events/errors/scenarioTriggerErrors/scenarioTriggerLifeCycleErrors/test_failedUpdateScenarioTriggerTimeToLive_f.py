"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.failedUpdateScenarioTriggerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioTriggerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioTriggerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioTriggerTimeToLive
    target = ScenarioTriggerTarget()
