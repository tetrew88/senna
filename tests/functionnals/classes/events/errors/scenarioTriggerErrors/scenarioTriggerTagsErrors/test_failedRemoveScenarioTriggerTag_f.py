"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.failedRemoveScenarioTriggerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveScenarioTriggerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveScenarioTriggerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveScenarioTriggerTag
    target = ScenarioTriggerTarget()
