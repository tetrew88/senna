"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioConditionExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioConditionExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioConditionExtraData
    target = ScenarioConditionTarget()
