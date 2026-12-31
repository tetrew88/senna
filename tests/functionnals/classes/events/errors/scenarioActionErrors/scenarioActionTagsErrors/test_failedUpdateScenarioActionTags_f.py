"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.failedUpdateScenarioActionTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioActionTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioActionTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioActionTags
    target = ScenarioActionTarget()
