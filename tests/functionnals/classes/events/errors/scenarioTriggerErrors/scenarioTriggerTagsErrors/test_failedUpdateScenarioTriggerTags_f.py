"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.failedUpdateScenarioTriggerTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioTriggerTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioTriggerTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioTriggerTags
    target = ScenarioTriggerTarget()
