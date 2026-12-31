"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioConditionSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioConditionSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioConditionSourceName
    target = ScenarioConditionTarget()
