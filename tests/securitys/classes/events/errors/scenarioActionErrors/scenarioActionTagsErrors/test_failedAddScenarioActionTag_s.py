"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.failedAddScenarioActionTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddScenarioActionTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddScenarioActionTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddScenarioActionTag
    target = ScenarioActionTarget()
