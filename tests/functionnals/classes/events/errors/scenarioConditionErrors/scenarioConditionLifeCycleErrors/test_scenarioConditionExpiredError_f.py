"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.scenarioConditionExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionExpiredError
    target = ScenarioConditionTarget()
