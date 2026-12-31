"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.scenarioConditionExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionExpiredError
    target = ScenarioConditionTarget()
