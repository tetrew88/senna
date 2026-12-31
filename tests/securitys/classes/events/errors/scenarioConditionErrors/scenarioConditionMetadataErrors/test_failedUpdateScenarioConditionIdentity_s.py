"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioConditionIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioConditionIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioConditionIdentity
    target = ScenarioConditionTarget()
