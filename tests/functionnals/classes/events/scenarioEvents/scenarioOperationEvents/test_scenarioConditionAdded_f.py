"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioConditionAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionAdded
    target = ScenarioTarget()
