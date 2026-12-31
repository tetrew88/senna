"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.failedAddScenarioTriggerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddScenarioTriggerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddScenarioTriggerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddScenarioTriggerTag
    target = ScenarioTriggerTarget()
