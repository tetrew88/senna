"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.failedAddScenarioTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddScenarioTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddScenarioTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddScenarioTag
    target = ScenarioTarget()
