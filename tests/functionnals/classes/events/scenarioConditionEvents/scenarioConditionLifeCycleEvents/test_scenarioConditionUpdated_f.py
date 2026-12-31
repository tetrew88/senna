"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionUpdated
    target = ScenarioConditionTarget()
