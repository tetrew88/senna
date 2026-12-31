"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioConditionSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioConditionSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioConditionSourceName
    target = ScenarioConditionTarget()
