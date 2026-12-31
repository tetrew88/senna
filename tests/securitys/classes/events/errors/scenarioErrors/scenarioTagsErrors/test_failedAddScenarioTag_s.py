"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.failedAddScenarioTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddScenarioTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddScenarioTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddScenarioTag
    target = ScenarioTarget()
