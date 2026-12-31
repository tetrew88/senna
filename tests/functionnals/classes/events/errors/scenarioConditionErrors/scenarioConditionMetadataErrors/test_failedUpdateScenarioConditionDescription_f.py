"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioConditionDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioConditionDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioConditionDescription
    target = ScenarioConditionTarget()
