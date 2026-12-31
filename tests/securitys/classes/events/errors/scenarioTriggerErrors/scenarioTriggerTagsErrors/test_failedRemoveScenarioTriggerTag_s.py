"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.failedRemoveScenarioTriggerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveScenarioTriggerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveScenarioTriggerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveScenarioTriggerTag
    target = ScenarioTriggerTarget()
