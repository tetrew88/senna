"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.failedUpdateScenarioTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioTags
    target = ScenarioTarget()
