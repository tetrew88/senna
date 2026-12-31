"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioConditionRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionRemoved
    target = ScenarioTarget()
