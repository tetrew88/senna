"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.failedChangeScenarioTriggerPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioTriggerPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioTriggerPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioTriggerPriority
    target = ScenarioTriggerTarget()
