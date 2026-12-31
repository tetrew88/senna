"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveScenarioCondition
    target = ScenarioTarget()
