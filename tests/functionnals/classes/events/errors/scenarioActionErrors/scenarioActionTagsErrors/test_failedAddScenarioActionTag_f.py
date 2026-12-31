"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.failedAddScenarioActionTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddScenarioActionTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddScenarioActionTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddScenarioActionTag
    target = ScenarioActionTarget()
