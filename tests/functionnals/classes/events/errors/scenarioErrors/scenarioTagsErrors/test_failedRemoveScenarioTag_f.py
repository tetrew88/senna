"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.failedRemoveScenarioTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveScenarioTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveScenarioTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveScenarioTag
    target = ScenarioTarget()
