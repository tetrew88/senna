"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.failedAddScenarioTriggerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddScenarioTriggerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddScenarioTriggerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddScenarioTriggerTag
    target = ScenarioTriggerTarget()
