"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionDisabled
    target = ScenarioConditionTarget()
