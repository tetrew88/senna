"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionCreated
    target = ScenarioConditionTarget()
