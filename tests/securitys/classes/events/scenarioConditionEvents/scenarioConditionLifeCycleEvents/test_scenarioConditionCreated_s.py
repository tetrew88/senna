"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionCreated
    target = ScenarioConditionTarget()
