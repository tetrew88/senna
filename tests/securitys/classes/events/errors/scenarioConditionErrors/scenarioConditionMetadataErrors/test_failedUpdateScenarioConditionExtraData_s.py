"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioConditionExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioConditionExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioConditionExtraData
    target = ScenarioConditionTarget()
