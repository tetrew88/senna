"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedChangeScenarioConditionPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioConditionPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioConditionPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioConditionPriority
    target = ScenarioConditionTarget()
