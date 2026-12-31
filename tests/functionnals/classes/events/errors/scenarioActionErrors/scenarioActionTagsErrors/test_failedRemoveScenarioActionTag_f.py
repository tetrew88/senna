"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.failedRemoveScenarioActionTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveScenarioActionTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveScenarioActionTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveScenarioActionTag
    target = ScenarioActionTarget()
