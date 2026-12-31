"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.failedUpdateScenarioTriggerTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioTriggerTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioTriggerTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioTriggerTags
    target = ScenarioTriggerTarget()
