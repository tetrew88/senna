"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionCloned
    target = ScenarioConditionTarget()
