"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.failedRemoveScenarioTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveScenarioTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveScenarioTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveScenarioTag
    target = ScenarioTarget()
