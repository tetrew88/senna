"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionUpdated
    target = ScenarioConditionTarget()
