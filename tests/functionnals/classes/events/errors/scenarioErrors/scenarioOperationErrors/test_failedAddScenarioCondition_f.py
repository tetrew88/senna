"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddScenarioCondition
    target = ScenarioTarget()
