"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioConditionDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioConditionDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioConditionDescription
    target = ScenarioConditionTarget()
