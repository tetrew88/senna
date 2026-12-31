"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioConditionIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioConditionIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioConditionIdentity
    target = ScenarioConditionTarget()
