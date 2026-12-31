"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.failedUpdateScenarioActionTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioActionTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioActionTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioActionTags
    target = ScenarioActionTarget()
