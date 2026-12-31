"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.failedUpdateScenarioTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioTags
    target = ScenarioTarget()
