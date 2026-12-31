"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.failedRemoveScenarioActionTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveScenarioActionTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveScenarioActionTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveScenarioActionTag
    target = ScenarioActionTarget()
